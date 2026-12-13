# Windows Autopatch Baseline

A practical reference configuration for Windows 11 quality updates with Microsoft Intune and Windows Autopatch. Designed for a fast, predictable rollout and a transparent end-user restart experience.

> **Status: v0.1.0 draft — not tenant-validated.** An independent community baseline, not an official Microsoft standard. Review the [validation plan](docs/08-validation.md) before deploying.

## At a glance

| Active ring | Target share | Quality deferral | Quality deadline | Grace period | Auto restart before deadline |
|---|---:|---:|---:|---:|---|
| Ring 1 — Pilot | 5% | 0 days | 1 day | 1 day | Yes |
| Ring 2 — Early adopters | 15% | 1 day | 1 day | 1 day | Yes |
| Ring 3 — Production | 80% | 2 days | 1 day | 2 days | Yes |

The percentages are target shares of dynamically distributed devices. The built-in Test and Last rings remain present; leaving them empty is an explicit validation item. Pilot membership must be representative, including at least two devices per tenant and everyday workstations used by workplace administrators where available.

## Architecture

```mermaid
flowchart TD
  A[Entra ID device groups] --> B[Windows Autopatch group]
  B --> C1[Ring 1: 5%]
  B --> C2[Ring 2: 15%]
  B --> C3[Ring 3: 80%]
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

## Documentation

| Guide | Purpose |
|---|---|
| [Architecture and groups](docs/01-architecture.md) | Components, scope, assignments and distribution |
| [Update ring settings](docs/02-update-rings.md) | Settings, definitions and policy precedence |
| [Quality update policies](docs/03-quality-update-policies.md) | Approvals, .NET Framework, Hotpatch, OOB and QMR |
| [Deployment timelines](docs/04-deployment-timelines.md) | Per-ring examples and late-returning devices |
| [End-user experience](docs/05-end-user-experience.md) | Notifications, active hours and forced restarts |
| [Implementation](docs/06-implementation.md) | Configuration and assignment checklist |
| [Operations](docs/07-operations.md) | Monitoring, pause, recovery and exceptions |
| [Validation](docs/08-validation.md) | Lab tests and publication gates |
| [Microsoft references](docs/sources.md) | Official documentation |

The [machine-readable baseline](baseline/windows-quality-updates.json) is a reference manifest, **not an importable Intune or Graph payload**. Run `python tests/validate_baseline.py` to check internal consistency.

## Scope

Standard managed Windows 11 information-worker devices: monthly quality updates, supported .NET Framework updates, out-of-band releases, Hotpatch and Quick machine recovery approvals. Feature update targets, driver and firmware management, applications, Windows Server, Windows 10 ESU and special-purpose devices require separate designs.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please include Windows version, policy evidence and observed behavior, together with a Microsoft reference. Do not include production tenant IDs, user names or device identifiers.

See [CHANGELOG.md](CHANGELOG.md) for baseline changes.
