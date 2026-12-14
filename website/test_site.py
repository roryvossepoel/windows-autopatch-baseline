"""Verify the generated page structure and the configuration tables."""
from html.parser import HTMLParser
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
source = (ROOT / "site/index.html").read_text(encoding="utf-8")
manifest = json.loads((ROOT / "baseline/windows-quality-updates.json").read_text(encoding="utf-8"))

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.anchors = []
        self.dialogs = set()
        self.triggers = []
        self.scripts = []
        self.rows = []
        self.row = None
        self.cell = None
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            assert attrs["id"] not in self.ids
            self.ids.add(attrs["id"])
        if tag == "dialog":
            assert attrs.get("id") and attrs.get("aria-labelledby")
            self.dialogs.add(attrs["id"])
        if tag == "a" and "data-dialog" in attrs:
            assert attrs.get("href", "").startswith("https://")
            self.triggers.append(attrs["data-dialog"])
        if tag == "script":
            self.scripts.append(attrs.get("src"))
        if tag == "a" and attrs.get("href", "").startswith("#"):
            self.anchors.append(attrs["href"][1:])
        if tag == "tr":
            self.row = []
        if tag in ("td", "th"):
            self.cell = []
    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)
    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.row.append("".join(self.cell).strip())
            self.cell = None
        if tag == "tr":
            self.rows.append(self.row)
            self.row = None

page = Page()
page.feed(source)
assert set(page.anchors) <= page.ids
assert {"group", "rings", "types", "deployment", "schedule", "quality", "additional", "overview", "policies", "experience", "resources"} <= page.ids
assert set(page.triggers) == page.dialogs
assert len(page.dialogs) == 13
assert page.scripts == ["guide.js"]
for r in manifest["rings"]:
    assert [r["name"] + " — " + r["role"], str(r["qualityDeferralDays"]), str(r["qualityDeadlineDays"]), str(r["qualityGraceDays"])] in page.rows
assert "@@" not in source
assert "The Ultimate Guide" in source
assert manifest["baselineVersion"] in source
assert "Test (unused)" in source and "Last (unused)" in source
assert ["Client update deferrals", "0", "0", "1", "2", "10"] in page.rows
assert ["Driver update deferrals", "0", "1", "1", "2", "10"] in page.rows
assert ["Hotpatch", "Enabled", "Enabled", "Enabled"] in page.rows
assert ["Quick machine recovery", "Automatically approve / 0 days", "Automatically approve / 0 days", "Automatically approve / 0 days"] in page.rows
categories = ("monthlySecurity", "monthlyNonSecurityPreview", "outOfBandSecurity", "outOfBandNonSecurity", "quickMachineRecovery")
if any((r["qualityPolicy"]["approvals"] or {}).get(k) is None for r in manifest["rings"] for k in categories):
    assert "Other approvals pending." in source
for label, key in [("Monthly security (B)", "monthlySecurity"), ("Non-security preview (D)", "monthlyNonSecurityPreview"), ("Security OOB", "outOfBandSecurity"), ("Non-security OOB", "outOfBandNonSecurity")]:
    row = next(r for r in page.rows if r[0] == label)
    for i, ring in enumerate(manifest["rings"], start=1):
        if (ring["qualityPolicy"]["approvals"] or {}).get(key) is None:
            assert row[i] == "Pending confirmation"
assert {p.name for p in (ROOT / "site").iterdir()} == {"index.html", "style.css", "guide.js", ".nojekyll"}
print("Configuration page checks passed.")
