# 09 — Other update workloads

[Home](../README.md)

The baseline recommends enabling all five update types, including feature, driver, Microsoft 365 Apps and Microsoft Edge updates alongside Windows quality updates. The settings below reflect the supplied configuration captured on 2026-12-13 and subsequently confirmed baseline choices. Timing and update target choices should be reviewed independently of the size-dependent ring distribution. Detailed settings not yet provided remain pending. For background on what each workload updates, its release cycle and user impact, see [Understanding update types](11-understanding-update-types.md).

## Driver updates

**Baseline recommendation:** In **Deployment settings > Driver updates**, select **Automatically approve** for all five rings. This applies to recommended drivers; other drivers can be approved manually. The configured driver deferral remains applicable. Test and Last are configured for completeness but remain empty.

| Ring | Approval method | Deferral | Shared quality/driver deadline | Shared grace period |
|---|---|---:|---:|---:|
| Test | Automatic | 0 | 1 | 0 |
| Ring1 | Automatic | 1 | 1 | 1 |
| Ring2 | Automatic | 1 | 1 | 1 |
| Ring3 | Automatic | 2 | 1 | 2 |
| Last | Automatic | 10 | 5 | 2 |

Values are in days. Ring1 and Ring2 have the same driver deferral; no separate driver validation interval is implied. For automatic driver approval, the deferral starts when the recommended driver is added to the relevant policy, not on the OEM's publication date or Patch Tuesday. See [Configure Windows driver update policies](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-driver-update-policy).

## Feature updates

**Baseline recommendation:** Enable feature update management, but pin the Autopatch group to a deliberately selected, supported Windows target version. The current reference configuration targets **Windows 11, version 25H2**. The design principle is a fixed, approved target, not a permanent requirement to stay on 25H2.

The generated feature update policy brings eligible devices below the target version up to that version. It prevents devices already at the target from moving to an unapproved newer feature release. Devices already running a newer version are not downgraded. Safeguard holds, device readiness and conflicting feature update policies must be considered. Monthly quality updates continue independently.

| Device or release scenario | Expected behavior |
|---|---|
| Device below approved target | Offered the approved target automatically when eligible. |
| Device at approved target | Remains on the approved version; continues quality servicing. |
| Microsoft releases a newer Windows version | Not offered under this policy merely because it has been released. |
| Device above approved target | Remains on its current version; no downgrade. |

### Release schedules

Keep feature update deferrals at zero, as recommended by Microsoft when using feature update policies. The policy controls the offered version and release timing; the update ring controls client-side enforcement and restart behavior once a feature update is offered.

| Ring | Deferral | Deadline | Grace period |
|---|---:|---:|---:|
| Test | 0 | 5 | 0 |
| Ring1 | 0 | 5 | 1 |
| Ring2 | 0 | 5 | 1 |
| Ring3 | 0 | 5 | 2 |
| Last | 0 | 5 | 2 |

### Controlled upgrade to a new Windows version

1. Review the support lifecycle, known issues, compatibility and business readiness of the proposed target.
2. Create a custom Windows feature update release in Windows Autopatch. Plan phased availability for Ring1, Ring2 and Ring3 separately from the monthly quality update schedule. Do not populate Test or Last.
3. Monitor installation and restart status and actively collect participant feedback before advancing the rollout. Respect applicable safeguard holds.
4. After the rollout is complete, update the Autopatch group's target version to the new approved release.

Do not simply raise the group's target to start a new rollout: Microsoft's Autopatch group policy uses immediate availability for eligible devices below the target. During a custom release, the targeted rings are removed from the group's feature update policy assignment as part of the service's release workflow. Review the effective assignments and ensure that the steady-state target is restored or updated when the rollout is complete. Review other feature update policies for overlapping newer targets. A fixed target is not a substitute for timely lifecycle management.

Sources: [Autopatch group policies](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-groups-policies), [Configure Windows feature update policies](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-feature-update-policy), [Manage Windows feature updates](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-feature-updates).

## Microsoft 365 Apps updates

**Monthly Enterprise Channel** is configured by the Autopatch group. Detailed deferrals, deadlines and application notification settings are not visible in the supplied screenshots and remain pending.

## Microsoft Edge updates

**Baseline recommendation:** Keep Microsoft Edge on **Stable** across Ring1, Ring2 and Ring3. Pilot and early-adopter devices use the same production browser channel as the rest of the organization; a preview browser channel is not part of this design for active devices.

| Ring | Channel |
|---|---|
| Test | Beta |
| Ring1 | Stable |
| Ring2 | Stable |
| Ring3 | Stable |
| Last | Stable |

The table retains the previously observed settings for the two unused built-in rings for completeness (Test: Beta; Last: Stable). They have no device assignments. Stable is the required channel for all three active rings. The unused Test ring's channel is not a requirement for any endpoint.

Source: [Autopatch group policies](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-groups-policies).
