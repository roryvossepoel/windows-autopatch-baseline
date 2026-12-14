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
        days = approval["deferralDays"]
        return f'Automatically approve / {days} {"day" if days == 1 else "days"}'
    return "Manual"

def svg(name):
    return f'<svg class="icon" aria-hidden="true"><use href="#i-{esc(name)}"/></svg>'

def ring_views(active):
    cards, dialogs, timing_rows = [], [], []
    descriptions = {
        "Ring1": ("Dynamic + IT workstations", "Validate updates on representative, daily-use devices before wider rollout.", "Let Autopatch select regular devices; also assign a representative subset of IT workstations through Assigned group. At least two representative pilot devices should be included.", "blue"),
        "Ring2": ("Dynamic + business users", "Validate important applications and business workflows during normal use.", "Let Autopatch select regular devices; also assign devices used by application administrators, functional administrators and key users. Participants report suspected regressions immediately.", "teal"),
        "Ring3": ("Remaining devices", "Roll out approved updates to the remaining production devices.", "Use the remaining percentage of the dynamic pool. No additional assigned group is recommended by default.", "green"),
    }
    for r in active:
        name = r["name"]
        id_ = name.lower()
        short, purpose, members, tone = descriptions[name]
        title = f'{name} — {r["role"]}'
        cards.append(f'<a class="ring-card {id_}" href="{DOC}/01-architecture.md" data-dialog="{id_}"><span class="ring-icon">{svg("people")}</span><span class="ring-text"><strong>{esc(title)}</strong><small>{esc(short)}</small></span>{svg("arrow")}</a>')
        values = [("Deferral",r["qualityDeferralDays"]),("Deadline",r["qualityDeadlineDays"]),("Grace period",r["qualityGraceDays"])]
        metrics = '<div class="metric-grid">' + "".join(f'<div class="metric"><span>{esc(label)}</span><strong>{esc(value)} {"day" if value == 1 else "days"}</strong></div>' for label,value in values) + '</div>'
        body = (
            '<dl class="explain-rows">'
            f'<div><dt>Purpose</dt><dd>{esc(purpose)}</dd></div>'
            f'<div><dt>Device selection</dt><dd>{esc(members)}</dd></div>'
            f'<div><dt>Client quality timing</dt><dd>{metrics}</dd></div>'
            '<div><dt>End-user behavior</dt><dd>Default notifications. Restart scheduling is available when permitted. Windows can enforce a pending restart after the effective deadline; earlier permitted restarts remain possible.</dd></div>'
            '</dl><p class="note">Dynamic percentages depend on fleet size. The cloud quality approval schedule is separate; see the quality update policy guide.</p>'
        )
        dialogs.append(
            f'<dialog id="{id_}" class="detail-dialog" aria-labelledby="{id_}-title">'
            f'<div class="dialog-header"><span class="icon-tile {tone}">{svg("people")}</span>'
            f'<div><p class="dialog-kicker">DEPLOYMENT RING</p><h2 id="{id_}-title">{esc(title)}</h2><p>{esc(short)}</p></div>'
            f'<form method="dialog"><button class="close-button" aria-label="Close dialog">{svg("close")}</button></form></div>'
            f'<div class="dialog-body">{body}</div><div class="dialog-footer">'
            f'<a href="{DOC}/01-architecture.md">View full guidance {svg("external")}</a>'
            '<form method="dialog"><button class="primary-link">Done</button></form></div></dialog>'
        )
        timing_rows.append(f'<tr><th scope="row"><span class="ring-dot {id_}"></span>{esc(title)}</th>' + "".join(f'<td>{esc(value)}</td>' for _,value in values) + '</tr>')
    timing_head = ["Ring"] + [f'{label} <a data-dialog="timers" href="{DOC}/04-deployment-timelines.md" aria-label="Explain {label.lower()}">{svg("info")}</a>' for label in ("Deferral","Deadline","Grace")]
    timing_table = '<div class="table-wrap timing-table"><table><thead><tr>' + "".join(f'<th scope="col">{label}</th>' for label in timing_head) + '</tr></thead><tbody>' + "".join(timing_rows) + '</tbody></table></div>'
    return "".join(cards), "".join(dialogs), timing_table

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
    categories = ("monthlySecurity", "monthlyNonSecurityPreview", "outOfBandSecurity", "outOfBandNonSecurity", "quickMachineRecovery")
    pending = any((r["qualityPolicy"]["approvals"] or {}).get(key) is None for r in active for key in categories)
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
    ring_cards, ring_dialogs, timing_table = ring_views(active)
    replacements = {
        "ACTIVE_COUNT": str(len(active)),
        "WORKLOAD_COUNT": str(len(group["enabledUpdateTypes"])),
        "RING_CARDS": ring_cards,
        "RING_DIALOGS": ring_dialogs,
        "TIMING_TABLE": timing_table,
        "QUALITY_STATUS": "Approvals pending" if pending else "Approval matrix",
        "QUALITY_STATUS_CLASS": "pending" if pending else "",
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
        "APPROVAL_NOTE": '<p class="note"><strong>QMR: automatic approval, 0 days in every active ring.</strong> Recovery fixes have no configured ring-based delay.</p>' + ('<p class="note"><strong>Other approvals pending.</strong> Do not deploy unconfirmed values. See the proposals in the detailed guide.</p>' if pending else ""),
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
    shutil.copyfile(ROOT / "website/guide.js", OUT / "guide.js")
    (OUT / ".nojekyll").touch()
    print(f"Built configuration guide for {m['baselineVersion']}.")

if __name__ == "__main__":
    build()
