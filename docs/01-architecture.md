# 01 — Architecture and groups

[Home](../README.md)

## Three layers of policy

| Component | Responsibility |
|---|---|
| Microsoft Entra ID source groups | Select eligible devices. |
| Windows Autopatch group | Registers devices, distributes them across deployment rings and creates the corresponding device groups and update ring policies. |
| Update ring policy | Configures client-side update behavior, deadlines and restarts. |
| Windows quality update policy | Controls approval and availability of individual quality release categories. |
| Windows Update client | Detects applicable releases, downloads, installs and restarts if needed. |

```mermaid
flowchart TD
 A[Eligible Windows devices] --> B[Autopatch group]
 P[Assigned pilot devices] --> C
 B --> C[Ring1 - Pilot]
 B --> D[Ring2 - Wider validation]
 B --> E[Ring3 - Production]
 C --> F[Generated device groups]
 D --> F
 E --> F
 F --> G[Autopatch update ring policies]
 F --> H[Cloud quality update policies]
 G --> I[Windows Update client]
 H --> I
```

## Group composition

**Autopatch group name:** `Windows Autopatch`

| Ring name suffix | Dynamic distribution | Assigned group | Purpose |
|---|---|---|---|
| Test | Not applicable | None | Built-in ring; unused |
| Ring1 | Size-dependent | Optional, if needed | Pilot |
| Ring2 | Size-dependent | Optional, if needed | Wider validation |
| Ring3 | Remaining percentage | None by default | Broad deployment |
| Last | Not applicable | None | Built-in ring; unused |

The saved group captured on 2026-12-13 uses 5%, 15% and 80% with no assigned groups. All approximate device counts were zero at capture. This confirms the saved group design, not actual device distribution. The percentages are not a normative baseline. The source group is tenant-specific and is intentionally not named here.

The five enabled update types are Quality updates, Feature updates, Driver updates, Microsoft 365 apps updates and Microsoft Edge updates. See [other update workloads](09-other-update-workloads.md).

Keep the two built-in rings without assigned groups, as shown in the saved configuration.

## Size-dependent ring distribution

The number and diversity of managed devices determine the split. Choose the pilot and wider-validation populations first; the rest forms the production population. Three active rings and their timing settings remain consistent across environments.

1. Count the eligible devices in the source group. Identify any devices that must be directly assigned to a ring.
2. Select at least two representative pilot devices, and more where hardware, software or operational risk requires it. Select a wider validation population for Ring2.
3. For the remaining dynamic pool, calculate each desired share as desired dynamic device count divided by total dynamic pool size, multiplied by 100. Round to accepted percentage values and allocate the remainder to Ring3.
4. Verify that dynamic percentages total 100% and that all three active rings have sufficient membership. Review actual membership after registration and whenever fleet composition changes.

### Illustrative sizing examples (not fixed thresholds)

| Dynamic pool size | Ring1 | Ring2 | Ring3 |
|---:|---:|---:|---:|
| 20 | 10% (2) | 20% (4) | 70% (14) |
| 100 | 5% (5) | 15% (15) | 80% (80) |
| 1,000 | 2% (20) | 8% (80) | 90% (900) |

The numbers in parentheses are nominal counts assuming no directly assigned devices. These examples are not policy thresholds or mandatory percentages. A formal sizing table has not been agreed yet.

Microsoft notes that actual dynamic distribution may differ from the selected percentages for Autopatch groups with fewer than 100 devices. Devices directly assigned to a ring are excluded from the dynamic pool. Use an assigned device group if specific pilot devices or a minimum count must be assured, then size the remaining dynamic pool accordingly. If the fleet cannot support three meaningful populated rings, document an exception rather than inventing a workable percentage.

Sources: [Register devices with Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/deploy/windows-autopatch-register-devices) and [Manage Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups).

## Pilot selection

Maintain at least two representative pilot devices per tenant, including a daily-use workstation. Include managed workstations of workplace administrators where available. Cover the major hardware models, Windows builds, critical applications and network scenarios. Use a separate device-based assigned pilot group rather than directly editing service-generated memberships.

Avoid overlapping source groups. Autopatch has conflict resolution rules, but these are not a substitute for intentional membership design. Validate effective ring membership and device readiness before attaching quality policies.

## Scope and ownership

Use one standard information-worker design per tenant or equivalent operational scope. Device-based groups only. Observed feature, driver, Microsoft 365 Apps and Edge settings are documented separately. Kiosks, shared or reboot-sensitive devices require separate strategies.

Sources: [Autopatch groups overview](https://learn.microsoft.com/windows/deployment/windows-autopatch/deploy/windows-autopatch-groups-overview) and [Manage Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups).
