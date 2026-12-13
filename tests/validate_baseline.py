"""Check internal consistency only; no connection to Intune."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
baseline = json.loads((ROOT / "baseline/windows-quality-updates.json").read_text())
rings = baseline["rings"]
assert baseline["referenceOnly"] is True
assert len(rings) == 3
assert [r["targetPercent"] for r in rings] == [5, 15, 80]
assert sum(r["targetPercent"] for r in rings) == 100
assert [r["qualityDeferralDays"] for r in rings] == [0, 1, 2]
assert [r["qualityDeadlineDays"] for r in rings] == [1, 1, 1]
assert [r["qualityGraceDays"] for r in rings] == [1, 1, 2]
for r in rings:
    assert r["autoRestartBeforeDeadline"]
    assert r["hotpatch"] == "allow"
    for category in ("monthlySecurity", "outOfBandSecurity", "quickMachineRecovery"):
        assert r["approvals"][category]["mode"] == "automatic"
        assert r["approvals"][category]["deferralDays"] == r["qualityDeferralDays"]
    for category in ("monthlyNonSecurityPreview", "outOfBandNonSecurity"):
        assert r["approvals"][category]["mode"] == "manual"
    d = r["qualityDeferralDays"]
    deadline = d + r["qualityDeadlineDays"]
    assert max(deadline, deadline + r["qualityGraceDays"]) == d + 1 + r["qualityGraceDays"]
assert [r["qualityDeferralDays"] + r["qualityDeadlineDays"] + r["qualityGraceDays"] for r in rings] == [2, 3, 5]
assert max(2 + 1, 2 + 2) == 4  # Ring 3, immediate install
assert max(6 + 1, 6 + 2) == 8  # Ring 3, late discovery
for path in ("README.md", "CHANGELOG.md", "CONTRIBUTING.md", "docs/sources.md"):
    assert (ROOT / path).is_file()
print("Baseline consistency checks passed; tenant validation is still required.")
