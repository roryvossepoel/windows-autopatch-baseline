# 09 — Other update workloads

[Home](../README.md)

Observed Autopatch group settings, captured on 2026-12-13. These workloads are enabled alongside quality updates. Timing and update target choices should be reviewed independently of the size-dependent ring distribution.

## Driver updates

All five rings use **Automatically approve** for recommended drivers. Other drivers can be approved manually.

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

| Ring | Channel |
|---|---|
| Test | Beta |
| Ring1 | Stable |
| Ring2 | Stable |
| Ring3 | Stable |
| Last | Stable |

Test and Last remain unpopulated in the intended design. Stable is therefore the channel for all three active rings.

Source: [Autopatch group policies](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-groups-policies).
