# Website setup

[Repository overview](../README.md) · [Website concept](../design/github-pages.md)

The documentation site uses Zensical and the existing canonical Markdown. The first setup is a preview; GitHub Pages must be configured intentionally before it is accessible at a public URL. The repository's visibility is unchanged.

## Local preview

From the repository root, use Python 3.11 or later:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r website/requirements.txt
.\.venv\Scripts\python.exe website/prepare.py
.\.venv\Scripts\zensical.exe serve
```

On Linux or macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r website/requirements.txt
.venv/bin/python website/prepare.py
.venv/bin/zensical serve
```

Open the local preview URL shown by Zensical. Rerun the staging command after editing the original Markdown. For a static build run `zensical build --clean` from the root using the installed virtual environment. The output is `site/`.

## Source and public content boundary

Edit the canonical files in the repository, not generated files. `website/prepare.py` stages an explicit file allowlist into `_guide_src/`, rewrites local Markdown links and GitHub alert syntax, checks navigation paths and reads the displayed baseline version from the JSON manifest. A new guide or screenshot must be explicitly added to the allowlist. Do not copy raw tenant exports or unreviewed private files into the published site.

## GitHub Pages publishing

Review the draft content, licensing and publication visibility first. If the repository's plan supports Pages, open the repository **Settings > Pages**, choose **GitHub Actions** as the source, then use the documentation publishing workflow once it is installed. GitHub Pages may be publicly accessible even when the source repository is private.

The intended default project address is `https://roryvossepoel.github.io/windows-autopatch-baseline/`. This is a proposed address, not a verified live site. The initial workflow will produce a build preview; publishing is a separate, intentional operation.

## Maintenance

Keep the dependency pinned and review upgrades. No external fonts, analytics or user data collection are deliberately configured. Validate the theme, Mermaid diagrams, search, mobile view and links after framework upgrades. English is canonical; translations, original screenshots and interactive tools are future additions.

Reference: [Zensical documentation](https://zensical.org/docs/) and [GitHub Pages publishing](https://zensical.org/docs/publish-your-site/).
