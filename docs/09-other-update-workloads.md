# 09 — Other update workloads

[Home](../README.md)

The baseline recommends enabling all five update types, including feature, driver, Microsoft 365 Apps and Microsoft Edge updates alongside Windows quality updates. The settings below reflect the supplied configuration captured on 2026-12-13 and subsequently confirmed baseline choices. Timing and update target choices should be reviewed independently of the size-dependent ring distribution. Detailed settings not yet provided remain pending.

## Driver updates

**Baseline recommendation:** In **Deployment settings > Driver updates**, select **Automatically approve** for all five rings. This applies to recommended drivers; other drivers can be approved manually. The configured driver deferral remains applicable. Test and Last are configured for completeness but remain empty.

| Ring | Approval method | Deferral | Shared quality/driver deadline | Shared grace period |
|---|---|---:|---:|---:|
| Test | Automatic | 0 | 1 | 0 |
| Ring1 | Automatic | 1 | 1 | 1 |
| Ring2 | Automatic | 1 | 1 | 1 |
| Ring3 | Automatic | 2 | 1 | 2 |
| Last | Automatic | 10 | 5 | 2 |

Values are in days. Ring1 and Ring2 have the same driver deferral; no separate driver validation interval is implied.

## Feature updates

Current observed target: **Windows 11, version 25H2**. This is a version-specific setting, not a permanently fixed target. The Autopatch group targets devices below that version; devices already at the target or above remain on their current version. A separate controlled feature rollout is appropriate before raising the target broadly.

| Ring | Deferral | Deadline | Grace period |
|---|---:|---:|---:|
| Test | 0 | 5 | 0 |
| Ring1 | 0 | 5 | 1 |
| Ring2 | 0 | 5 | 1 |
| Ring3 | 0 | 5 | 2 |
| Last | 0 | 5 | 2 |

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
