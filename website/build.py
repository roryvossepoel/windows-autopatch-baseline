"""Generate a dependency-free configuration site from the canonical manifest."""
import html
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site"
REPO = "https://github.com/roryvossepoel/windows-autopatch-baseline"
DOC = REPO + "/blob/main/docs"

def esc(value):
    return html.escape(str(value), quote=True)

def table(headers, rows, *, unused_cols=(), schedule=False):
    cls = ' class="ring-schedule"' if schedule else ""
    def cell(tag, value, index, *, scope=None):
        classes = []
        if index in unused_cols:
            classes.append("unused")
        if "Pending" in str(value) or "Review required" in str(value):
            classes.append("pending")
        if str(value) in ("Enabled", "Stable", "Automatically approve"):
            classes.append("enabled")
        attrs = (' class="' + " ".join(classes) + '"') if classes else ""
        if scope:
            attrs += ' scope="' + scope + '"'
        return f"<{tag}{attrs}>{esc(value)}</{tag}>"
    head = "".join(cell("th", v, i, scope="col") for i, v in enumerate(headers))
    body = "".join("<tr>" + "".join(cell("th" if i == 0 else "td", v, i,
        scope="row" if i == 0 else None) for i, v in enumerate(row)) + "</tr>" for row in rows)
    return f'<div class="table-wrap"><table{cls}><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'

def approval_text(approval):
    if approval is None:
        return "Pending confirmation"
    if approval["mode"] == "automatic":
        return f'Automatic / {approval["deferralDays"]} days'
    return "Manual"

def build():
    m = json.loads((ROOT / "baseline/windows-quality-updates.json").read_text(encoding="utf-8"))
    active = m["rings"]
    all_rings = [m["systemRingSettings"][0], *active, m["systemRingSettings"][1]]
    common = m["commonSettings"]
    group = m["autopatchGroup"]
    extra = m["additionalWindowsUpdateSettings"]
    rh = ["Setting"] + [r["name"] + (" (unused)" if r in m["systemRingSettings"] else "") for r in all_rings]
    def schedule(fields):
        return table(rh, [[label, *[r[key] for r in all_rings]] for label, key in fields],
                     unused_cols=(1, 5), schedule=True)
    quality_rows = [
        ["Hotpatch", *["Enabled" if r["qualityPolicy"]["hotpatchEnabled"] else "Disabled" for r in active]]
    ]
    for label, key in [
        ("Monthly security (B)", "monthlySecurity"),
        ("Non-security preview (D)", "monthlyNonSecurityPreview"),
        ("Security OOB", "outOfBandSecurity"),
        ("Non-security OOB", "outOfBandNonSecurity"),
        ("Quick machine recovery", "quickMachineRecovery"),
    ]:
        quality_rows.append([label, *[approval_text((r["qualityPolicy"]["approvals"] or {}).get(key)) for r in active]])
    pending = any(r["qualityPolicy"]["approvals"] is None for r in active)
    proposal_labels = {
        "Update/AllowTemporaryEnterpriseFeatureControl": "Allow Temporary Enterprise Feature Control",
        "Update/DisableWUfBSafeguards": "Disable safeguards for Feature Updates",
        "Update/ManagePreviewBuilds": "Manage Preview Builds",
        "Update/NoUpdateNotificationsDuringActiveHours": "No update notifications during active hours",
    }
    proposal_values = {
        "Update/AllowTemporaryEnterpriseFeatureControl": "Not allowed",
        "Update/DisableWUfBSafeguards": "Disabled — safeguards remain active",
        "Update/ManagePreviewBuilds": "Disable Preview builds",
        "Update/NoUpdateNotificationsDuringActiveHours": "Disabled",
    }
    proposals = [["Allow Optional Content", f'{extra["optionalContent"]["recommendedValue"]} — Don’t receive optional updates']]
    for control in extra["proposedControls"]:
        key = control["csp"]
        proposals.append([proposal_labels[key], f'{control["recommendedValue"]} — {proposal_values[key]}'])
    replacements = {
        "REPO": REPO, "DOC": DOC, "VERSION": esc(m["baselineVersion"]),
        "GROUP_TABLE": table(["Setting", "Value"], [
            ["Name (example)", group["name"]],
            ["Deployment rings", "Ring1, Ring2, Ring3"],
            ["Dynamic groups", group["sourceGroup"]],
        ]),
        "RINGS_TABLE": table(["Ring", "Dynamic distribution", "Assigned group"], [
            ["Test (unused)", "None", "None"],
            ["Ring1 — Pilot", "Size-dependent", "Selected IT workstations"],
            ["Ring2 — Early adopters", "Size-dependent", "Application administrators and key users"],
            ["Ring3 — Production", "Remainder", "None by default"],
            ["Last (unused)", "None", "None"],
        ]),
        "TYPES_TABLE": table(["Update type", "Selection"], [[x, "Enabled"] for x in group["enabledUpdateTypes"]]),
        "DEPLOYMENT_TABLE": table(["Setting", "Value"], [
            ["Feature update target", common["featureUpdateTargetVersion"] + " (approved reference target)"],
            ["Driver updates — approval (all rings)", group["driverApprovalRecommendation"]["method"]],
            ["Microsoft 365 Apps — channel", common["microsoft365AppsChannel"]],
            ["Microsoft Edge — channel (active rings)", group["edgeChannelRecommendation"]["channel"]],
            ["Microsoft Edge — Test (unused)", all_rings[0]["edgeChannel"] + " (unused)"],
            ["Microsoft 365 Apps — detailed schedule", common["microsoft365AppsSchedule"] or "Pending confirmation"],
        ]),
        "QUALITY_SCHEDULE": schedule([
            ("Client update deferrals", "qualityDeferralDays"),
            ("Driver update deferrals", "driverDeferralDays"),
            ("Deadline", "qualityDeadlineDays"),
            ("Grace period", "qualityGraceDays"),
        ]),
        "FEATURE_SCHEDULE": schedule([
            ("Feature update deferrals", "featureDeferralDays"),
            ("Deadline", "featureDeadlineDays"),
            ("Grace period", "featureGraceDays"),
        ]),
        "BEHAVIOR_TABLE": table(["Setting", "All rings"], [
            ["Automatic update behavior", common["automaticUpdateBehavior"]],
            ["Install and restart option", common["installAndRestartOption"]],
            ["Notification", common["notifications"]],
            ["Auto reboot before deadline", common["autoRestartBeforeDeadline"] if common["autoRestartBeforeDeadline"] is not None else "Pending confirmation"],
            ["Active hours", common["activeHours"] or "Pending confirmation"],
            ["Release schedule preset", common["releaseSchedulePreset"] or "Pending confirmation"],
        ]),
        "QUALITY_POLICY_TABLE": table(["Setting", *[r["name"] for r in active]], quality_rows, schedule=True),
        "APPROVAL_NOTE": '<p class="note"><strong>Approval matrix pending.</strong> Do not deploy unconfirmed approval values. See the draft proposal in the detailed guide.</p>' if pending else "",
        "ADDITIONAL_TABLE": table(["Settings Catalog setting", "Value", "CSP"], [
            ['Remove access to "Pause updates" feature', "Enabled" if extra["userPauseAccess"]["value"] == 1 else "Disabled", extra["userPauseAccess"]["csp"]],
            ["Remove access to use all Windows Update features", "Disabled" if extra["manualScanAccess"]["value"] == 0 else "Enabled", extra["manualScanAccess"]["csp"]],
        ]),
        "PROPOSED_TABLE": table(["Setting", "Proposed value"], proposals),
    }
    template = (ROOT / "website/index.html").read_text(encoding="utf-8")
    keys = set(re.findall(r"@@([A-Z_]+)@@", template))
    if keys != set(replacements):
        raise ValueError(f"Template tokens mismatch: {keys ^ set(replacements)}")
    output = re.sub(r"@@([A-Z_]+)@@", lambda match: replacements[match[1]], template)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / "index.html").write_text(output, encoding="utf-8")
    shutil.copyfile(ROOT / "website/stylesheets/guide.css", OUT / "style.css")
    (OUT / ".nojekyll").touch()
    print(f"Built configuration guide for {m['baselineVersion']}.")

if __name__ == "__main__":
    build()
