# 08 — Validation

[Home](../README.md)

**All tenant and device tests are pending in v0.1.0 draft.** Reference documentation and local configuration checks are not a substitute for deployment evidence.

| ID | Test | Expected evidence |
|---|---|---|
| A01 | Create three custom rings and retain Test/Last with zero devices | Saved group and membership report; verify supported composition |
| A02 | Distribute devices and assign pilot workstations | Actual 5/15/80 dynamic targets, at least two representative pilot devices, no unintended overlaps |
| A03 | Check generated update ring settings | Full settings export or screenshots for all rings; compare against baseline |
| Q01 | Assign per-ring cloud quality policies | One effective policy per device, matching target group and approvals |
| Q02 | Compare cloud and client deferrals | Cloud timing wins for supported releases; no additive delay |
| Q03 | Validate .NET Framework handling | Supported releases follow cloud policy; 3.5 follows client settings |
| Q04 | Validate Hotpatch and quarterly baseline | Eligible vs noneligible device behavior; restart requirements |
| Q05 | Validate security/non-security OOB approval | Effective approval mode and deferral; no unplanned optional deployment |
| Q06 | Verify QMR settings | Recovery readiness and approved remediation behavior in isolated lab |
| T01 | Immediate versus delayed scan/installation | Discovery, restart-pending and effective deadline evidence |
| T02 | Offline device returns Monday | Countdown starts at actual discovery if never offered before |
| U01 | Notification preference off | Observed notifications, including final warning |
| U02 | Notification preference on | Initial toast and normal restart suppression behavior |
| U03 | User schedules restart | Warning and successful completion |
| U04 | No user restart until enforcement | Final dialog, enforcement during active hours where applicable |
| U05 | Early automatic restart | Observed behavior outside active hours |
| O01 | Pause and early approval in lab | No new offerings after pause when applicable; audit evidence |

## Record template

For each test record tenant alias (not real ID), OS build, device type, ring, effective settings, update KB, notification preference, release/offer/discovery/installation/restart timestamps, result and sanitized evidence. Record deviations explicitly.

## Publication gates

Resolve pending settings, verify test cases and group composition, capture actual screenshots, reconcile approval behavior with operational requirements, and have a second administrator review. Select a license before public publication. Do not label the baseline validated or release 1.0 until evidence is complete.
