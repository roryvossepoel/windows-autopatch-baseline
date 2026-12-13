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
 P[Assigned group: selected IT workstations] --> C
 B --> C[Ring1 - Pilot]
 B --> D[Ring2 - Wider validation]
 Q[Assigned group: selected business workstations] --> D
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
| Ring1 | Size-dependent | Selected IT workstations — recommended addition | Pilot |
| Ring2 | Size-dependent | Selected business workstations — recommended addition | Wider validation |
| Ring3 | Remaining percentage | None by default | Broad deployment |
| Last | Not applicable | None | Built-in ring; unused |

The saved group captured on 2026-12-13 uses 5%, 15% and 80% with no assigned groups. All approximate device counts were zero at capture. This confirms the saved group design, not actual device distribution. The percentages are not a normative baseline. The source group is tenant-specific and is intentionally not named here.

### Update types

Enable all five update types in the Autopatch group. This is an explicit baseline recommendation, not an optional extension.

| Update type | Baseline selection |
|---|---|
| Quality updates | Enabled (preselected in the wizard) |
| Feature updates | Enabled |
| Driver updates | Enabled |
| Microsoft 365 apps updates | Enabled |
| Microsoft Edge updates | Enabled |

Set driver approval to **Automatically approve** for every ring. Use Microsoft Edge **Stable** for all active rings. See [other update workloads](09-other-update-workloads.md) for the corresponding deployment settings.

### Test and Last — deliberately unused

This baseline uses exactly three active deployment rings: Ring1, Ring2 and Ring3. Retain the built-in Test and Last rings and their generated policies, but leave both rings empty. Set their Assigned group to None; dynamic group distribution is not applicable. Do not include them in the percentage calculation. Ring1 is the pilot ring, so a separate Test population is unnecessary in this design. Ring3 is the final production wave, so a separate Last population is not used. Verify that both built-in rings have zero devices after registration and during routine membership reviews. Their release schedules are recorded for completeness, not as additional rollout waves.

## Size-dependent ring distribution

The number and diversity of managed devices determine the split. Choose the pilot and wider-validation populations first; the rest forms the production population. Three active rings and their timing settings remain consistent across environments.

1. Count the unique eligible devices across the source and assigned groups. Identify the selected IT devices to assign explicitly to Ring1 and business devices to assign explicitly to Ring2.
2. Subtract directly assigned devices from the dynamic pool if they are also present in the dynamic source. Determine the desired automatically selected pilot and wider-validation populations; keep a meaningful regular-device sample in Ring1 in addition to the IT devices. Maintain at least two representative pilot devices overall.
3. For the remaining dynamic pool, calculate each desired share as desired dynamic device count divided by total dynamic pool size, multiplied by 100. Round to accepted percentage values and allocate the remainder to Ring3. Neither the IT addition nor the business addition consumes its ring's dynamic percentage.
4. Verify that dynamic percentages total 100% and that all three active rings have sufficient membership. Review actual membership after registration and whenever fleet composition changes.

### Illustrative sizing examples (not fixed thresholds)

| Dynamic pool size | Ring1 | Ring2 | Ring3 |
|---:|---:|---:|---:|
| 20 | 10% (2) | 20% (4) | 70% (14) |
| 100 | 5% (5) | 15% (15) | 80% (80) |
| 1,000 | 2% (20) | 8% (80) | 90% (900) |

The numbers in parentheses are nominal counts assuming no directly assigned devices. These examples are not policy thresholds or mandatory percentages. A formal sizing table has not been agreed yet.

Microsoft notes that actual dynamic distribution may differ from the selected percentages for Autopatch groups with fewer than 100 devices. Devices directly assigned to a ring are excluded from the dynamic pool. Use the recommended Ring1 assigned IT device group and Ring2 assigned business device group in addition to dynamic selection, and size the remaining dynamic pool accordingly. If the fleet cannot support three meaningful populated rings, document an exception rather than inventing a workable percentage.

Sources: [Register devices with Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/deploy/windows-autopatch-register-devices) and [Manage Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups).

## Recommended ring additions

| Ring | Recommended additional membership | Rationale |
|---|---|---|
| Ring1 | A representative subset of IT workstations through Assigned group, in addition to dynamic distribution | IT experiences the same updates as regular pilot users and can identify and investigate issues early. |
| Ring2 | Workstations of selected application administrators, functional administrators, key users and business representatives through Assigned group, in addition to dynamic distribution | Validate important business applications and processes in daily use. Participants actively report suspected problems immediately. |
| Ring3 | No additional assigned group by default. | Keep broad production distribution simple. |
| Test / Last | None | Remain unused in this design. |

### Ring1 — combine dynamic and assigned distribution

Keep the Ring1 **Dynamic group distribution** checkbox enabled. Create a dedicated, device-based Microsoft Entra group containing selected IT workstations (for example, workplace engineering, service desk and support devices). In the Autopatch group, edit **Deployment rings and distribution**, and choose **Add group to ring** in the **Assigned group** column for Ring1. Do not edit the Autopatch-generated ring membership directly. The example group name `AP-Windows-Ring1-IT` is a naming suggestion, not a required convention.

Use managed workstations that are actually used during the working day. Include a suitable subset of IT rather than assigning the entire organization automatically; preserve support continuity and avoid a pilot composed solely of administrators. Select a named group owner and review membership regularly.

Autopatch removes directly assigned devices from the dynamic distribution pool before calculating the percentages. It then adds the explicitly assigned IT devices to Ring1 alongside the automatic allocation. These are additional devices in the ring, not an additional percentage or duplicated membership. If a selected IT device is also in the dynamic source group, the assignment takes precedence within this design. Avoid conflicting direct assignments to multiple rings or Autopatch groups.

### Ring2 — combine dynamic and assigned business validation

Keep Ring2 dynamic distribution enabled. Create a separate device-based Entra group, for example `AP-Windows-Ring2-Business`, containing the daily-use workstations of selected application administrators, functional administrators, key users and business representatives. Add it using **Assigned group > Add group to ring** in the Autopatch group. Select participants to cover important business applications and processes across departments, rather than only IT. Agree on participation and the incident reporting route in advance. Participants should use their normal applications after updating and immediately report any suspected regressions. Assigned business devices are excluded from the dynamic pool and supplement the dynamically selected Ring2 population, just like assigned IT workstations in Ring1. See [participation and communication](10-participation.md).

### Worked example — 1,000 unique eligible devices

Assume 20 IT devices are directly assigned to Ring1 and 20 business devices to Ring2, all already in the source group and without overlap between the assigned groups. The dynamic pool is therefore 960 devices. For illustration only, use a 5/15/80 dynamic split.

| Ring | Dynamic share | Nominal dynamic count | Directly assigned | Total |
|---|---:|---:|---:|---:|
| Ring1 | 5% | 48 | 20 | 68 |
| Ring2 | 15% | 144 | 20 | 164 |
| Ring3 | 80% | 768 | 0 | 768 |
| **Total** | **100%** | **960** | **40** | **1,000** |

Ring1 contains 68 devices (6.8% of the fleet) and Ring2 contains 164 (16.4%). Their configured dynamic shares remain 5% and 15% of the 960-device pool. Real allocations can differ due to service rounding and registration readiness. The percentages and numbers of assigned devices are illustrative, not baseline requirements.

Sources: [Register devices with Windows Autopatch groups — calculate dynamic distribution and assign devices](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/deploy/windows-autopatch-register-devices) and [Manage Windows Autopatch groups — deployment ring composition and conflict resolution](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups).

## Pilot selection

Maintain at least two representative pilot devices per tenant, including a daily-use workstation. Include managed workstations of workplace administrators where available. Cover the major hardware models, Windows builds, critical applications and network scenarios. Use a separate device-based assigned pilot group rather than directly editing service-generated memberships.

Avoid overlapping source groups. Autopatch has conflict resolution rules, but these are not a substitute for intentional membership design. Validate effective ring membership and device readiness before attaching quality policies.

## Scope and ownership

Use one standard information-worker design per tenant or equivalent operational scope. Device-based groups only. Observed feature, driver, Microsoft 365 Apps and Edge settings are documented separately. Kiosks, shared or reboot-sensitive devices require separate strategies.

Sources: [Autopatch groups overview](https://learn.microsoft.com/windows/deployment/windows-autopatch/deploy/windows-autopatch-groups-overview) and [Manage Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups).
