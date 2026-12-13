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
 B --> C[Ring 1 - 5 percent]
 B --> D[Ring 2 - 15 percent]
 B --> E[Ring 3 - 80 percent]
 C --> F[Generated device groups]
 D --> F
 E --> F
 F --> G[Autopatch update ring policies]
 F --> H[Cloud quality update policies]
 G --> I[Windows Update client]
 H --> I
```

## Group composition

| Ring | Dynamic share | Assigned membership | Purpose |
|---|---:|---|---|
| Test | Not supported | Intended empty | Built-in ring |
| Ring 1 | 5% | Representative pilot devices | Early validation |
| Ring 2 | 15% | None planned | Wider validation |
| Ring 3 | 80% | None planned | Broad deployment |
| Last | Not supported | Intended empty | Built-in ring |

Microsoft supports mixing dynamic and assigned distribution in custom rings. Keep the two built-in rings; they cannot be deleted or renamed. Confirm in a lab that the wizard accepts both without devices, or with dedicated empty assigned groups if required. Do not silently substitute a different deployment model.

The 5/15/80 split is the target of the dynamically distributed pool, not a guarantee of exact final counts. Explicitly assigned pilot devices can affect the final proportions. Example: a 1,000-device dynamic pool has nominal targets of 50, 150 and 800 devices before accounting for explicit assignments and service rounding. Measure actual membership after synchronization.

## Pilot selection

Maintain at least two representative pilot devices per tenant, including a daily-use workstation. Include managed workstations of workplace administrators where available. Cover the major hardware models, Windows builds, critical applications and network scenarios. Use a separate device-based assigned pilot group rather than directly editing service-generated memberships.

Avoid overlapping source groups. Autopatch has conflict resolution rules, but these are not a substitute for intentional membership design. Validate effective ring membership and device readiness before attaching quality policies.

## Scope and ownership

Use one standard information-worker design per tenant or equivalent operational scope. Device-based groups only. Feature updates, driver and firmware deployments, application updates, kiosks, shared or reboot-sensitive devices require separate strategies.

Sources: [Autopatch groups overview](https://learn.microsoft.com/windows/deployment/windows-autopatch/deploy/windows-autopatch-groups-overview) and [Manage Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups).
