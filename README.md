# Windows Autopatch Baseline

**Windows Autopatch — The Ultimate Guide**

An independent, living reference guide for Windows Autopatch, Windows Update management and modern Windows servicing. Understand the technology, implement a practical configuration baseline, and stay current with changes from Microsoft.

The repository retains its baseline name. The Ultimate Guide is the broader documentation concept; the versioned baseline remains its implementation reference.

> **Status: v0.5.0 draft — group and release schedules observed in Intune; QMR approval confirmed as a baseline design choice; other cloud approvals and client behavior pending.** An independent community baseline, not an official Microsoft standard. Review the [validation plan](docs/08-validation.md) before deploying.

## At a glance

> [!IMPORTANT]
> **Only Ring1, Ring2 and Ring3 are used.** Test and Last are retained as built-in Autopatch rings but deliberately remain empty. Do not assign device groups to them. All dynamic distribution is allocated to the three active rings, with selected IT workstations additionally assigned to Ring1 and selected business workstations to Ring2.

| Ring | Dynamic share | Client quality deferral | Driver deferral | Quality/driver deadline | Grace period |
|---|---:|---:|---:|---:|---:|
| Test (unused) | — | 0 | 0 | 1 | 0 |
| Ring1 — Pilot | Size-dependent | 0 | 1 | 1 | 1 |
| Ring2 — Early adopters | Size-dependent | 1 | 1 | 1 | 1 |
| Ring3 — Production | Remainder | 2 | 2 | 1 | 2 |
| Last (unused) | — | 10 | 10 | 5 | 2 |

All timing values are in days. All rings use **Automatically install and restart**, **Not applicable** for install and restart option, and **Default notifications**.

Three active rings are standard; their percentages are not. Let Autopatch distribute eligible devices across all three active rings using percentages suited to the dynamic pool size. In addition, assign a representative subset of IT workstations to Ring1 and selected application administrators, functional administrators and key users' workstations to Ring2 using **Assigned group** in the Autopatch group. These devices supplement the dynamic allocation and are excluded from the dynamic pool before percentages are calculated. Invited participants in both rings are expected to use their workstations normally and report suspected update-related issues immediately. See [participation and email templates](docs/10-participation.md). Maintain at least two representative pilot devices per tenant, including a daily-use workstation. See [ring sizing](docs/01-architecture.md#size-dependent-ring-distribution) and [recommended ring additions](docs/01-architecture.md#recommended-ring-additions).

The captured example shows 5/15/80 with no assigned groups and zero approximate devices in each ring. This is an example, not a mandatory split. Test and Last remain unused.

Three separate Windows quality update policies are assigned, one named for each active ring, with Hotpatch enabled. Quick machine recovery (QMR) updates must be automatically approved with **0 days deferral in all three active rings**. Recovery fixes are intentionally not staged behind routine quality update waves. Other approval modes, cloud deferrals and exact group assignments await detailed evidence. The client ring deferrals above are not confirmed cloud quality deferrals. See [Quality update policies](docs/03-quality-update-policies.md).

## Update types

Enable all five update types in the Windows Autopatch group.

**New to Windows servicing?** Start with [Understanding update types](docs/11-understanding-update-types.md) for a plain-language explanation of each update, its release cadence, the governing policy, restart requirements and the end-user experience.

| Update type | Baseline selection |
|---|---|
| Quality updates | Enabled (preselected in the wizard) |
| Feature updates | Enabled |
| Driver updates | Enabled |
| Microsoft 365 apps updates | Enabled |
| Microsoft Edge updates | Enabled |

For feature updates, keep a fixed, supported Windows target version (current reference: **Windows 11, version 25H2**). Do not automatically advance to a newly released Windows version. Use a separately planned, phased feature update release before advancing the Autopatch group's target version. Devices below the configured target can still be upgraded automatically to that target. See [Feature updates](docs/09-other-update-workloads.md#feature-updates).

For driver updates, select **Automatically approve** in every deployment ring. This setting applies to recommended drivers. Other drivers can be approved manually when needed. The separate driver deferrals in the release schedule remain applicable.

For Microsoft Edge updates, select **Stable** for Ring1, Ring2 and Ring3. All devices in the active rings remain on the production channel; deployment rings do not require a separate Edge preview channel. Test and Last remain unused.

The baseline uses Windows Autopatch to manage all five workloads. Each workload has its own applicable deployment settings; selecting an update type does not imply identical release timing or restart behavior. See [other update workloads](docs/09-other-update-workloads.md).

## Understanding update timing and the user experience

| Term | In plain language |
|---|---|
| Deferral | How long to wait before an automatically approved quality release becomes available. |
| Deadline | How much time Windows has to install the discovered update. |
| Grace period | How much time Windows allows to manage a required restart after installation. |
| Effective deadline | The later of the discovery-based deadline and the restart-pending-based grace period; after this point a required restart can be enforced even during active hours. |

Monthly Windows security updates normally arrive on the second Tuesday at 10:00 AM US Pacific time. For office-hour devices in much of Europe and Asia, the first practical opportunity to detect or install the Ring1 update is often Wednesday. Devices online outside office hours can update earlier. A calendar date in the service is not the same as the actual restart time on a device.

Read [Deployment timelines](docs/04-deployment-timelines.md) for time-zone conversions, the three active rings, overlapping timers and offline-device scenarios. Read [End-user experience](docs/05-end-user-experience.md) for restart options, notifications and enforcement. 

## Additional Windows Update settings

The baseline disables user-initiated update pauses. Manual checking for eligible updates remains available as a design choice. Both settings are independent of cloud release approvals. Further recommended effective client settings are documented for review; configure only settings not already owned by another policy. See [Microsoft guidance and additional Windows Update settings](docs/12-additional-windows-update-settings.md).

## Architecture

```mermaid
flowchart TD
  A[Entra ID device groups] --> B[Windows Autopatch group]
  B --> C1[Ring1: Pilot]
  P[Assigned group: IT workstations] --> C1
  B --> C2[Ring2: Early adopters]
  Q[Assigned group: business workstations] --> C2
  B --> C3[Ring3: Production]
  C1 --> D[Autopatch-managed update ring policies]
  C2 --> D
  C3 --> D
  C1 --> E[Per-ring cloud quality update policies]
  C2 --> E
  C3 --> E
  D --> F[Windows Update client: installation and restart]
  E --> F
```

Cloud quality update policies govern release approvals and availability. Update rings govern client-side update behavior, deadlines and restarts. Cloud quality deferrals override client deferrals; they do not add together.

## Stay current

The guide is intended to be maintained continuously. See [Maintenance and source monitoring](docs/16-maintenance.md) and [Microsoft documentation and blogs](docs/sources.md). New announcements do not automatically change the recommended configuration. Scheduled source monitoring is not yet enabled.

## Documentation

| Guide | Purpose |
|---|---|
| [Understanding update types](docs/11-understanding-update-types.md) | Start here: release categories, servicing methods, policy ownership and user impact |
| [Architecture and groups](docs/01-architecture.md) | Components, scope, assignments and distribution |
| [Update ring settings](docs/02-update-rings.md) | Settings, definitions and policy precedence |
| [Quality update policies](docs/03-quality-update-policies.md) | Approvals, .NET Framework, Hotpatch, OOB and QMR |
| [Deployment timelines](docs/04-deployment-timelines.md) | Per-ring examples and late-returning devices |
| [End-user experience](docs/05-end-user-experience.md) | Notifications, active hours and forced restarts; original screenshots planned |
| [Implementation](docs/06-implementation.md) | Configuration and assignment checklist |
| [Operations](docs/07-operations.md) | Monitoring, pause, recovery and exceptions |
| [Validation](docs/08-validation.md) | Lab tests and publication gates |
| [Other update workloads](docs/09-other-update-workloads.md) | Driver, feature, Microsoft 365 Apps and Edge configuration |
| [Participation and communication](docs/10-participation.md) | IT and business participant responsibilities and invitation emails |
| [Microsoft guidance and additional settings](docs/12-additional-windows-update-settings.md) | Microsoft recommendations, user pause restrictions and manual update access |
| [Readiness and migration](docs/13-readiness-and-migration.md) | Prerequisites, supported scope and controlled migration |
| [Troubleshooting](docs/14-troubleshooting.md) | Read-only diagnostics and failure-stage triage |
| [Publication roadmap](docs/15-publication-roadmap.md) | Remaining work, validation gates and release criteria |
| [Maintenance and source monitoring](docs/16-maintenance.md) | Official sources, review cadence and controlled changes |
| [Microsoft documentation and blogs](docs/sources.md) | Official documentation, release information and selected product-team posts |

The [machine-readable baseline](baseline/windows-quality-updates.json) is a reference manifest, **not an importable Intune or Graph payload**. Run `python tests/validate_baseline.py` to check internal consistency.

## Scope

Standard managed Windows 11 information-worker devices: monthly quality updates, supported .NET Framework updates, out-of-band releases, Hotpatch and Quick machine recovery approvals. Feature, driver, Microsoft 365 Apps and Edge updates are also enabled as part of the recommended baseline. Their deployment settings are documented separately from the quality-update design. The current feature target (25H2) is version-dependent. Windows Server, Windows 10 ESU and special-purpose devices require separate designs.

## Documentation website

The website is a compact, configuration-first guide. Its tables are generated from the reference JSON; detailed explanations remain in the canonical Markdown. See [website setup](website/README.md) for preview and publication.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please include Windows version, policy evidence and observed behavior, together with a Microsoft reference. Do not include production tenant IDs, user names or device identifiers.

See [CHANGELOG.md](CHANGELOG.md) for baseline changes.
