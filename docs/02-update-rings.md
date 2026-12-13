# 02 — Update ring settings

[Home](../README.md)

## Configuration matrix

| Setting | Ring 1 | Ring 2 | Ring 3 |
|---|---|---|---|
| Release schedule preset | Information worker | Information worker | Information worker |
| Quality update deferral (days) | 0 | 1 | 2 |
| Use deadline settings | Allow | Allow | Allow |
| Deadline for quality updates (days) | 1 | 1 | 1 |
| Grace period (days) | 1 | 1 | 2 |
| Auto reboot before deadline | Yes | Yes | Yes |
| Active hours | Dynamic (proposed) | Dynamic (proposed) | Dynamic (proposed) |
| Update notifications | Windows default (proposed) | Windows default (proposed) | Windows default (proposed) |
| Automatic update behavior | Verify effective preset | Verify effective preset | Verify effective preset |

These are proposed baseline values. Capture the full generated Intune settings and compare them with this table before broad deployment. Feature update settings are outside this baseline.

## Meaning and behavior

| Setting | Meaning |
|---|---|
| Deferral | Time from release before an automatically approved update becomes eligible for offering. Cloud quality policy takes priority for cloud-managed releases. |
| Detection | A Windows Update scan discovers an applicable update. Being online does not guarantee immediate discovery. |
| Deadline | Countdown starts at the initial scan discovery for modern Windows quality deadline policies. The update can install earlier. |
| Grace period | Countdown begins at restart pending, after installation. Provides time for restart management, not a guaranteed restart-free interval. |
| Auto reboot before deadline | Permits an earlier automatic restart outside active hours, subject to client settings and user scheduling. |
| Active hours | Protect against ordinary automatic restarts during working hours, but not against an enforced restart after expiry. |

For modern Windows 11 quality compliance deadline policies:

```text
deadlineEnd = initialScanDiscovery + qualityDeadline
graceEnd = restartRequired + qualityGrace
effectiveRestartDeadline = max(deadlineEnd, graceEnd)
```

This is the enforcement threshold, not an exact restart appointment. The deadline and grace timers can overlap. A no-restart update does not enter the restart branch.

## CSP mapping

| Intune setting | Update CSP |
|---|---|
| Quality deferral | DeferQualityUpdatesPeriodInDays |
| Quality deadline | ConfigureDeadlineForQualityUpdates |
| Quality grace | ConfigureDeadlineGracePeriod |
| Auto reboot before deadline = Yes | ConfigureDeadlineNoAutoRebootForQualityUpdates = 0 |
| Update notification display | UpdateNotificationLevel |

Inspect the effective policy rather than applying a second configuration profile that conflicts with the generated update ring. The inverse name of the no-auto-reboot CSP is intentional.

## Policy precedence

Cloud quality deferrals override client-side deferrals for supported releases. Other ring settings, including deadlines and grace periods, remain effective. Assign one quality policy per device. Overlapping quality policies are not a way to combine schedules.

Sources: [Autopatch group policies](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-groups-policies), [Update ring settings](https://learn.microsoft.com/intune/device-updates/windows/ref-update-ring-settings), [Compliance deadlines](https://learn.microsoft.com/windows/deployment/update/wufb-compliancedeadlines), [Update CSP](https://learn.microsoft.com/windows/client-management/mdm/policy-csp-update).
