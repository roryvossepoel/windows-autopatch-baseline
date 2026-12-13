"""Stage only reviewed guide sources; never modify the original Markdown."""
from pathlib import Path
import json
import posixpath
import re
import shutil
import tomllib

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_guide_src"

GUIDES = [
    "01-architecture", "02-update-rings", "03-quality-update-policies",
    "04-deployment-timelines", "05-end-user-experience", "06-implementation",
    "07-operations", "08-validation", "09-other-update-workloads",
    "10-participation", "11-understanding-update-types",
    "12-additional-windows-update-settings", "13-readiness-and-migration",
    "14-troubleshooting", "15-publication-roadmap", "16-maintenance", "sources",
]
FILES = {
    **{f"docs/{name}.md": f"docs/{name}.md" for name in GUIDES},
    "README.md": "baseline-overview.md",
    "CHANGELOG.md": "CHANGELOG.md",
    "CONTRIBUTING.md": "CONTRIBUTING.md",
    "design/github-pages.md": "design/github-pages.md",
    "docs/assets/restart-notifications/README.md": "docs/assets/restart-notifications/index.md",
    "baseline/windows-quality-updates.json": "baseline/windows-quality-updates.json",
    "website/README.md": "website/setup.md",
    "website/index.md": "index.md",
    "website/stylesheets/guide.css": "stylesheets/guide.css",
}
LINK = re.compile(r"(\]\()([^()\s]+)(\))")
ALERT = re.compile(r"^> \[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$")
ALERT_TYPES = {"NOTE": "note", "TIP": "tip", "IMPORTANT": "important",
               "WARNING": "warning", "CAUTION": "danger"}

def rewrite(text, src, dest):
    def link(match):
        href = match[2]
        if href.startswith(("#", "//")) or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", href):
            return match[0]
        path, sep, anchor = href.partition("#")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(src), path))
        if target not in FILES:
            raise ValueError(f"{src}: unstaged local link {href}")
        relative = posixpath.relpath(FILES[target], posixpath.dirname(dest) or ".")
        return match[1] + relative + (sep + anchor if sep else "") + match[3]

    lines = text.splitlines()
    result = []
    i = 0
    fence = None
    while i < len(lines):
        line = lines[i]
        marker = re.match(r"^\s*(" + chr(96) + r"{3,}|~{3,})", line)
        if marker:
            char = marker[1][0]
            if fence is None:
                fence = char
            elif fence == char:
                fence = None
            result.append(line)
            i += 1
            continue
        alert = ALERT.fullmatch(line) if not fence else None
        if alert:
            result.append(f'!!! {ALERT_TYPES[alert[1]]} "{alert[1].title()}"')
            i += 1
            while i < len(lines) and lines[i].startswith(">"):
                result.append("    " + LINK.sub(link, lines[i][1:].lstrip(" ")))
                i += 1
            continue
        result.append(line if fence else LINK.sub(link, line))
        i += 1
    return "\n".join(result) + "\n"

def main():
    if len(set(FILES.values())) != len(FILES):
        raise ValueError("Duplicate staged destination")
    for src in FILES:
        if not (ROOT / src).is_file():
            raise FileNotFoundError(src)
    if OUT.exists():
        shutil.rmtree(OUT)
    version = json.loads((ROOT / "baseline/windows-quality-updates.json")
                         .read_text(encoding="utf-8"))["baselineVersion"]
    for src, dest in FILES.items():
        target = OUT / dest
        target.parent.mkdir(parents=True, exist_ok=True)
        if src.endswith(".md"):
            content = (ROOT / src).read_text(encoding="utf-8")
            if src == "website/index.md":
                content = content.replace("{{ BASELINE_VERSION }}", version)
            target.write_text(rewrite(content, src, dest), encoding="utf-8")
        else:
            shutil.copyfile(ROOT / src, target)

    def verify_nav(items):
        for item in items:
            if isinstance(item, dict):
                verify_nav(item.values())
            elif isinstance(item, list):
                verify_nav(item)
            elif not (OUT / item).is_file():
                raise FileNotFoundError(f"Navigation: {item}")
    config = tomllib.loads((ROOT / "zensical.toml").read_text(encoding="utf-8"))
    verify_nav(config["project"]["nav"])
    print(f"Staged {len(FILES)} allowed files for baseline {version}.")

if __name__ == "__main__":
    main()
