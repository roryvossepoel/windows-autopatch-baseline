# 02 — Update ring settings

[Home](../README.md)

## Confirmed release schedules

The values below are transcribed from the saved Autopatch group and generated policy overview captured on 2026-12-13. All timing values are in days.

| Setting | Test | Ring1 | Ring2 | Ring3 | Last |
|---|---:|---:|---:|---:|---:|
| Client update deferrals | 0 | 0 | 1 | 2 | 10 |
| Driver update deferrals | 0 | 1 | 1 | 2 | 10 |
| Quality and driver deadline | 1 | 1 | 1 | 1 | 5 |
| Quality and driver grace period | 0 | 1 | 1 | 2 | 2 |
| Feature update deferrals | 0 | 0 | 0 | 0 | 0 |
| Feature update deadline | 5 | 5 | 5 | 5 | 5 |
| Feature update grace period | 0 | 1 | 1 | 2 | 2 |

Quality and driver updates have separate availability deferrals but share the deadline and grace period. Feature updates have separate deadlines and grace periods. All five rings retain a feature update deferral of zero because the feature update policy, not the ring deferral, controls the eligible Windows target version and release availability. A zero deferral does not authorize an upgrade to an unapproved newer Windows version. See [Feature updates](09-other-update-workloads.md#feature-updates). Test and Last retain their generated settings despite being unused.

## Windows update installation, reboot, and notification behavior

| Setting | All five rings |
|---|---|
| Automatic update behavior | Automatically install and restart |
| Install and restart option | Not applicable |
| Notification | Default notifications |

The previous draft's assumed early-restart flag, active hours and release schedule preset are not verified in these screenshots. Capture the individual generated update ring properties and notification View detail dialog before finalizing these values. The client timing settings are independent of device distribution percentages.

## Meaning and behavior

| Setting | Meaning |
|---|---|
| Deferral | Time from release before an automatically approved update becomes eligible for offering. Cloud quality policy takes priority for cloud-managed releases. |
| Detection | A Windows Update scan discovers an applicable update. Being online does not guarantee immediate discovery. |
| Deadline | Time allowed before required installation. For modern Windows 11 quality and feature deadline policies, countdown starts at initial scan discovery; installation can occur sooner. |
| Grace period | Countdown begins at restart pending, after installation. Provides time for restart management, not a guaranteed restart-free interval. |
| Auto reboot before deadline (if enabled) | Permits an earlier automatic restart outside active hours, subject to client settings and user scheduling. |
| Active hours | Protect against ordinary automatic restarts during working hours, but not against an enforced restart after expiry. |

For modern Windows 11 quality compliance deadline policies:

```text
deadlineEnd = initialScanDiscovery + qualityDeadline
graceEnd = restartRequired + qualityGrace
effectiveRestartDeadline = max(deadlineEnd, graceEnd)
```

This is the enforcement threshold, not an exact restart appointment. The deadline and grace timers can overlap. A no-restart update does not enter the restart branch. Autopatch's calculated target compliance date is a separate reporting concept (release or approval date plus applicable deferral/deadline). It is not the actual device restart timestamp. For plain-language definitions, time-zone-aware examples and separate ring timelines, see [Deployment timelines](04-deployment-timelines.md).

## CSP mapping

| Intune setting | Update CSP |
|---|---|
| Quality deferral | DeferQualityUpdatesPeriodInDays |
| Quality deadline | ConfigureDeadlineForQualityUpdates |
| Quality grace | ConfigureDeadlineGracePeriod |
| Auto reboot before deadline = Yes | ConfigureDeadlineNoAutoRebootForQualityUpdates = 0 |
| Update notification display | UpdateNotificationLevel |

Inspect the effective policy rather than applying a second configuration profile that conflicts with the generated update ring. The inverse name of the no-auto-reboot CSP is intentional.

## Additional Windows Update settings

See [additional settings](12-additional-windows-update-settings.md) for user pause restrictions and the proposed manual scan setting. Verify generated Autopatch policy values before adding a Settings Catalog profile.

## Policy precedence

Cloud quality deferrals override client-side deferrals for supported releases. Other ring settings, including deadlines and grace periods, remain effective. Assign one quality policy per device. Overlapping quality policies are not a way to combine schedules.

Sources: [Autopatch group policies](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-groups-policies), [Update ring settings](https://learn.microsoft.com/intune/device-updates/windows/ref-update-ring-settings), [Compliance deadlines](https://learn.microsoft.com/windows/deployment/update/wufb-compliancedeadlines), [Update CSP](https://learn.microsoft.com/windows/client-management/mdm/policy-csp-update).
