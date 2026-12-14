"""Check consistency of the reference manifest; no Intune connection."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
baseline = json.loads((ROOT / "baseline/windows-quality-updates.json").read_text())
rings = baseline["rings"]
strategy = baseline["distributionStrategy"]
assert baseline["referenceOnly"] is True
assert baseline["additionalWindowsUpdateSettings"]["userPauseAccess"]["value"] == 1
assert baseline["additionalWindowsUpdateSettings"]["manualScanAccess"]["recommendedValue"] == 0
assert baseline["additionalWindowsUpdateSettings"]["manualScanAccess"]["value"] == 0
assert baseline["additionalWindowsUpdateSettings"]["optionalContent"]["recommendedValue"] == 0
assert baseline["qmrServiceBehavior"]["supplementaryRecoveryCspRequired"] is False
assert baseline["autopatchGroup"]["enabledUpdateTypes"] == ["Quality updates", "Feature updates", "Driver updates", "Microsoft 365 apps updates", "Microsoft Edge updates"]
assert baseline["autopatchGroup"]["driverApprovalRecommendation"]["method"] == "Automatically approve"
assert baseline["autopatchGroup"]["driverApprovalRecommendation"]["appliesTo"] == ["Test", "Ring1", "Ring2", "Ring3", "Last"]
assert baseline["autopatchGroup"]["edgeChannelRecommendation"]["channel"] == "Stable"
feature = baseline["autopatchGroup"]["featureUpdateRecommendation"]
assert feature["managementEnabled"] and feature["mode"] == "fixed-approved-target"
assert feature["referenceTargetVersion"] == baseline["commonSettings"]["featureUpdateTargetVersion"]
assert feature["automaticallyAdvanceTarget"] is False
assert feature["referenceTargetIsPermanent"] is False
assert feature["automaticallyUpgradeBelowTargetWhenEligible"] is True
assert feature["allowDowngrade"] is False
assert feature["updateGroupTargetAfterRollout"] is True
assert all(r["featureDeferralDays"] == 0 for r in rings + baseline["systemRingSettings"])
assert all(r["edgeChannel"] == "Stable" for r in rings)
assert [r["name"] for r in rings] == ["Ring1", "Ring2", "Ring3"]
assert strategy["fixedPercentages"] is False
assert strategy["minimumPilotDevices"] == 2
assert all(r["targetPercent"] is None for r in rings)
assert strategy["examplesAreNormative"] is False
assert all(r["distribution"] == "dynamic-and-assigned" for r in rings[:2])
assert baseline["businessValidation"]["assignedBusinessGroup"]["supplementsDynamicSelection"] is True
assert baseline["businessValidation"]["assignedBusinessGroup"]["excludedFromDynamicPool"] is True
assert baseline["participation"]["appliesTo"] == ["Ring1", "Ring2"]
assert baseline["participation"]["automaticHealthGate"] is False
assert baseline["pilot"]["assignedITGroup"]["supplementsDynamicSelection"] is True
assert baseline["pilot"]["assignedITGroup"]["excludedFromDynamicPool"] is True
combined = strategy["combinedDistributionExample"]
assert combined["normative"] is False
assert combined["dynamicPoolSize"] == combined["totalUniqueEligibleDevices"] - sum(combined["assignedCounts"])
assert sum(combined["percentages"]) == 100
assert all(n * 100 == p * combined["dynamicPoolSize"] for n, p in zip(combined["nominalDynamicCounts"], combined["percentages"]))
assert combined["totalRingCounts"] == [a + b for a, b in zip(combined["assignedCounts"], combined["nominalDynamicCounts"])]
assert sum(combined["totalRingCounts"]) == combined["totalUniqueEligibleDevices"]
for ex in strategy["examples"]:
    assert sum(ex["percentages"]) == 100
    assert sum(ex["nominalCounts"]) == ex["deviceCount"]
    assert ex["nominalCounts"][0] >= strategy["minimumPilotDevices"]
    assert all(n * 100 == p * ex["deviceCount"]
               for p, n in zip(ex["percentages"], ex["nominalCounts"]))
assert [r["qualityDeferralDays"] for r in rings] == [0, 1, 2]
assert [r["driverDeferralDays"] for r in rings] == [1, 1, 2]
assert [r["qualityDeadlineDays"] for r in rings] == [1, 1, 1]
assert [r["qualityGraceDays"] for r in rings] == [1, 1, 2]
assert all(r["featureDeferralDays"] == 0 and r["featureDeadlineDays"] == 5 for r in rings)
assert [r["featureGraceDays"] for r in rings] == [1, 1, 2]
assert all(r["qualityPolicy"]["hotpatchEnabled"] for r in rings)
for r in rings:
    approval = r["qualityPolicy"]["approvals"]
    assert approval["quickMachineRecovery"] == {"mode": "automatic", "deferralDays": 0}
    assert "quickMachineRecovery" not in r["qualityPolicy"]["proposedApprovals"]
    assert not set(approval).intersection(r["qualityPolicy"]["proposedApprovals"])
assert baseline["qmrServiceBehavior"]["baselineApproval"]["mode"] == "automatic"
assert baseline["qmrServiceBehavior"]["baselineApproval"]["deferralDays"] == 0
assert baseline["qmrServiceBehavior"]["baselineApproval"]["appliesTo"] == [r["name"] for r in rings]
assert [r["name"] for r in baseline["systemRingSettings"]] == ["Test", "Last"]
assert [r["qualityDeferralDays"] for r in baseline["systemRingSettings"]] == [0, 10]
assert [r["driverDeferralDays"] for r in baseline["systemRingSettings"]] == [0, 10]
assert [r["qualityDeadlineDays"] for r in baseline["systemRingSettings"]] == [1, 5]
assert [r["qualityGraceDays"] for r in baseline["systemRingSettings"]] == [0, 2]
assert [r["qualityDeferralDays"] + r["qualityDeadlineDays"] + r["qualityGraceDays"] for r in rings] == [2, 3, 5]
assert max(2 + 1, 2 + 2) == 4
assert max(6 + 1, 6 + 2) == 8

# Worked office-hours examples: elapsed hours from the illustrative CET release.
# Tue 19:00 -> Wed/Thu/Fri 09:00; installation completes one hour later.
for discovered, installed, grace, expected in ((14, 15, 1, 39), (38, 39, 1, 63), (62, 63, 2, 111), (134, 135, 2, 183)):
    assert max(discovered + 24, installed + grace * 24) == expected
for path in ("README.md", "CHANGELOG.md", "CONTRIBUTING.md", "docs/sources.md", "docs/09-other-update-workloads.md", "docs/10-participation.md"):
    assert (ROOT / path).is_file()
print("Baseline consistency checks passed; detailed policy and tenant validation still required.")
