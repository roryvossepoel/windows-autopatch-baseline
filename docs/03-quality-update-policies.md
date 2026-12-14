# 03 — Quality update policies

[Home](../README.md)

Create a separate cloud quality update policy for each active ring. Assign it to the corresponding Autopatch-managed device group. These policies govern which supported releases are approved and when they become available. They do not replace the client-side deadline, grace or restart settings.

## Confirmed policy overview

Three assigned Windows quality update policies are visible, named `Windows Autopatch Quality Update Policy - Windows Autopatch - Ring1`, `Ring2` and `Ring3` (same prefix). Hotpatch is enabled for all three. Exact assigned groups and approval details are not visible in the overview. The QMR approval below is a confirmed baseline design decision dated 14 December 2026, not an observed tenant configuration.

## Quality update policy matrix

Only the QMR approval and observed Hotpatch enablement are confirmed baseline choices here. All other approval values are proposals pending review; do not deploy them as final settings.

| Update category | Ring1 | Ring2 | Ring3 | Status |
|---|---|---|---|---|
| Monthly security updates (B) | Automatic / 0 days | Automatic / 1 day | Automatic / 2 days | Proposed |
| Monthly non-security preview (D) | Manual | Manual | Manual | Proposed |
| Out-of-band security | Automatic / 0 days | Automatic / 1 day | Automatic / 2 days | Proposed |
| Out-of-band non-security | Manual | Manual | Manual | Proposed |
| Quick machine recovery | Automatically approve / 0 days | Automatically approve / 0 days | Automatically approve / 0 days | Confirmed baseline |
| Hotpatch | Allow | Allow | Allow | Observed enabled |

Non-security OOB approval is a draft decision: the same manual-review principle as other non-security releases is proposed. Review whether the operational requirement calls for automatic approval instead.

## Update types

For a standalone explanation of each update type, the release cadence, the normal Hotpatch calendar, the difference between security and non-security OOB updates, and the practical user experience, see [Understanding update types](11-understanding-update-types.md). The approval matrix above distinguishes confirmed baseline choices from proposed settings; it is not a description of the Microsoft release cycle.

| Type | Typical release cadence | Restart behavior |
|---|---|---|
| Monthly OS security (B) | Second Tuesday of each month | Standard cumulative releases generally require restart. |
| Optional non-security preview (D) | Typically fourth week | May require restart. Not automatically approved. |
| Security or non-security OOB | As required | Depends on the release. Review its KB. |
| Supported .NET Framework | Monthly security/preview or OOB as applicable | Depends on the update and whether affected components are in use. |
| Hotpatch | Monthly security updates on eligible devices, with quarterly baselines | Baseline months require a restart; intervening hotpatch months normally do not require a restart for the OS hotpatch itself. |
| Quick machine recovery | As required to address boot-critical incidents | Recovery remediation is a different workflow, not an ordinary desktop restart schedule. |

## .NET Framework

On supported Windows 11 devices, cloud policy approval and deferral apply to both OS and supported .NET Framework updates in each release category. Individual .NET Framework releases can be reviewed and paused separately. .NET Framework 3.5 updates are outside cloud quality approval management and use client-side settings. Windows 10 ESU has different .NET behavior and is outside this baseline. Standalone modern .NET runtimes are not the same as Windows .NET Framework servicing.

## Hotpatch

The normal quarterly cadence is a baseline update followed by two hotpatch months. A baseline update includes the cumulative changes and requires a restart. The two intervening security hotpatch releases normally avoid an OS restart. Unplanned baseline releases, another pending update or unsupported device state can still require one. Check current eligibility (Windows edition, build, licensing and device prerequisites). Non-eligible devices receive applicable standard updates. A device with hotpatch enabled does not receive approved non-security updates through this workflow; disable hotpatch intentionally if such a release is required and assess the restart and return-to-hotpatch impact.

## Quick machine recovery

Windows Autopatch automatically enables cloud remediation and automatic remediation on enrolled devices. Autopatch takes precedence over local Recovery CSP, GPO and script configuration for these controls; a supplemental Recovery CSP is not required. Approve or pause Microsoft remediation releases in the cloud quality policy. Windows RE readiness and recovery network access must still be verified. **Required baseline configuration:** Set the Quick machine recovery updates approval method to **Automatically approve** and **Make updates available after** to **0 days** in Ring1, Ring2 and Ring3. These remediations address devices unable to boot normally; deliberately do not introduce a ring-based delay. Zero deferral removes the configured waiting period, not the time needed to detect, download and apply an applicable recovery fix. A suitable Microsoft remediation and working recovery environment/network remain necessary.

If an existing quality update policy uses manual QMR approval, Microsoft requires a replacement policy to change its approval method. Plan a controlled assignment transition and avoid overlapping cloud quality policies. Administrators can still pause a problematic QMR release; pausing does not roll back installed fixes.

Test recovery only in an isolated lab. See [Microsoft Learn — QMR approvals](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/windows-autopatch-quick-machine-recovery-updates).

## Conflicts and exceptions

Cloud policy deferrals supersede legacy ring deferrals for managed releases; they are not added together. For overlapping cloud quality policies, Microsoft documents that the policy approving the newest release takes precedence. Avoid overlapping assignments. An automatically approved release can be approved early, or paused when necessary. Changing approval mode may require a new policy. Use a controlled change process.

Sources: [Quality and .NET Framework updates](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview), [Release cycle](https://learn.microsoft.com/windows/deployment/update/release-cycle), [Hotpatch](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-hotpatch), [QMR](https://learn.microsoft.com/windows/configuration/quick-machine-recovery), [Autopatch QMR approvals](https://learn.microsoft.com/windows/deployment/windows-autopatch/monitor/windows-autopatch-quick-machine-recovery-updates).
