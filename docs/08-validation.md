# 08 — Validation

[Home](../README.md)

**Saved group and release schedules have been observed in Intune; runtime and detailed quality policy tests are pending in v0.5.0 draft.** Reference documentation and local configuration checks are not a substitute for deployment evidence.

| ID | Test | Expected evidence |
|---|---|---|
| A01 | Create three custom rings and retain Test/Last with zero devices | Saved group without Test/Last assigned groups observed; verify actual membership after registration |
| A02 | Distribute devices and assign pilot workstations | Tenant-specific dynamic targets totaling 100%, at least two representative pilot devices, wider validation and production populations, no unintended overlaps |
| A03 | Check generated update ring settings | Release schedules observed; detailed generated settings, active hours and early-restart flag pending |
| A04 | Combine dynamic distribution and assigned IT group in Ring1 | Ring1 contains both automatically selected regular devices and explicitly assigned IT devices; assigned devices are excluded from the dynamic pool; no duplicate membership; percentages total 100% of the dynamic pool |
| A05 | Combine dynamic distribution and assigned business group in Ring2 | Ring2 contains automatically selected devices and assigned application administrator/key user workstations; assigned devices excluded from dynamic pool |
| A06 | Verify participation and reporting process | Ring1 and Ring2 participants understand their role and the agreed incident route; update owner can receive and triage reports in time for subsequent rollout |
| F01 | Verify fixed feature update target | Eligible devices below target can upgrade; devices at target do not receive unapproved newer versions; devices above target are not downgraded |
| F02 | Verify controlled feature update release | New version is deployed through a separately planned custom release; target version and effective assignments are verified after rollout completion |
| Q01 | Assign per-ring cloud quality policies | One effective policy per device, matching target group and approvals |
| Q02 | Compare cloud and client deferrals | Cloud timing wins for supported releases; no additive delay |
| Q03 | Validate .NET Framework handling | Supported releases follow cloud policy; 3.5 follows client settings |
| Q04 | Validate Hotpatch and quarterly baseline | Eligible vs noneligible device behavior; restart requirements |
| Q05 | Validate security/non-security OOB approval | Effective approval mode and deferral; no unplanned optional deployment |
| Q06 | Verify QMR settings | Automatically approve and 0 days deferral in Ring1, Ring2 and Ring3; verify effective assignments, Autopatch-managed enablement, WinRE and recovery connectivity; validate remediation behavior in isolated lab; no competing Recovery CSP |
| T01 | Immediate versus delayed scan/installation | Discovery, restart-pending and effective deadline evidence |
| T02 | Offline device returns Monday | Countdown starts at actual discovery if never offered before |
| T03 | Local time zone and publication timing | Record release UTC, device time zone and actual first scan; compare office-hours devices with overnight-online devices; verify daylight saving and weekend behavior |
| T04 | Compare target compliance date with client enforcement | Separate service-calculated compliance date from actual discovery, installation, grace and effective deadline |
| T05 | Previously discovered update and weekend power-off | Verify that existing timer is not assumed to reset; observe restart behavior after reconnection |
| U01 | Notification preference off | Observed notifications, including final warning |
| U02 | Notification preference on | Initial toast and normal restart suppression behavior |
| U03 | User schedules restart | Warning and successful completion |
| U04 | No user restart until enforcement | Approaching-deadline dialog, mandatory 15-minute warning and actual enforcement during active hours where applicable; record timestamps |
| U05 | Early automatic restart | Observed behavior outside active hours |
| U06 | Capture original Windows 11 25H2 screenshots for each restart stage | Sanitized local screenshots with build and timing metadata; see [capture checklist](assets/restart-notifications/README.md). Original screenshots are pending. |
| O01 | Pause and early approval in lab | No new offerings after pause when applicable; audit evidence |
| O02 | Verify additional Windows Update settings | User pause access removed, manual scan available; effective CSP and assignments verified; no conflicting policies |
| O03 | Validate additional proposed client controls after approval | Optional content, preview builds, safeguards, feature control and notification visibility match the chosen effective values |
| U07 | Test manual update scan if allowed | Eligible approved update is offered; future/deferred and unapproved cloud-managed releases remain unavailable; record actual behavior |

## Record template

For each test record tenant alias (not real ID), OS build, device type, ring, effective settings, update KB, notification preference, time zone, release UTC and local offer/discovery/installation/restart/notification timestamps, result and sanitized evidence. Record deviations explicitly.

## Publication gates

Resolve pending settings, verify test cases and group composition, capture actual screenshots, reconcile approval behavior with operational requirements, and have a second administrator review. Select a license before public publication. Do not label the baseline validated or release 1.0 until evidence is complete.
