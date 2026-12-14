# 04 — Deployment timelines

[Home](../README.md) · [Update ring settings](02-update-rings.md) · [End-user experience](05-end-user-experience.md)

This chapter explains when an update becomes available, when a Windows 11 device has to install it, and when a required restart can be enforced. It also explains why Patch Tuesday is often experienced as Patch Wednesday in European and Asian workplaces.

> [!IMPORTANT]
> The configured release schedule is not an exact restart appointment for every device. The device's own scan, installation and restart-pending timestamps determine its effective deadline. Routine monthly security approval and cloud deferral details are still pending confirmation. The worked examples below assume automatic approval with a cloud deferral equal to the observed client deferral. QMR is intentionally excluded from these staged examples: its confirmed baseline approval is automatic with zero deferral in every active ring. No policy value is changed by these examples.

## 1. Understand the terms

| Term | Meaning | Starts when | Ends when |
|---|---|---|---|
| Release | Microsoft publishes an update. | Publication by Microsoft. | Not a timer. |
| Deferral | Hold back an automatically approved update before offering it. | For managed quality updates, release publication. | The configured waiting period expires. |
| Availability / eligibility | An applicable, approved release can be offered to the device. | Approval and any deferral permit offering. | Not an installation guarantee. |
| Detection / discovery | A Windows Update scan first identifies the applicable offered update. | The device scans successfully. | Not a timer itself. |
| Deadline | Time before Windows requires installation. | Initial scan discovery on current Windows 11 compliance policies. | Discovery + configured deadline. |
| Restart pending | The update is installed but needs a restart to complete. | Installation reaches the restart-required state. | Required restart completes. |
| Grace period | Time to manage a required restart. | Restart pending, not release or download. | Restart pending + configured grace period. |
| Effective deadline | The threshold for mandatory restart enforcement. | Calculated from both client timers. | The later of the deadline end and grace end. |
| Active hours | Device-local period when normal automatic restart should be avoided. | User/device/policy-defined hours. | Does not block enforcement after the effective deadline. |

Deferral is about **availability**, deadline about **required installation**, and grace about **restart management**. An update can install before the deadline. The grace period is not a promise that the computer will never restart during that interval: voluntary and permitted automatic restarts can occur earlier.

For automatically approved cloud quality updates, the cloud policy's deferral takes precedence over the client ring deferral. Do not add them together. Manual approval controls when an update is offered instead of an automatic deferral. Driver policy deferrals begin when a recommended driver is added to the policy; feature update availability is controlled by its own policy.

## 2. How the timers interact

For modern Windows 11 quality and feature compliance deadline policies (Windows 11 22H2 and later):

```text
installationDeadline = firstScanDiscovery + configuredDeadline
graceEnd             = restartPending + configuredGrace
effectiveDeadline    = max(installationDeadline, graceEnd)
```

These formulas explain the documented timer model; actual completion depends on device availability, connectivity, applicable policies and Windows' restart notification workflow.

```mermaid
flowchart LR
 A["Microsoft release"] -->|Deferral| B["Available"]
 B --> C["Device scan discovers update"]
 C -->|Deadline timer| D["Installation required"]
 C --> E["Download and install"]
 E --> F["Restart pending"]
 F -->|Grace timer| G["Grace ends"]
 D --> H["Later of both timer ends"]
 G --> H
 H --> I["Mandatory restart enforcement if still pending"]
 F --> J["Earlier voluntary or permitted automatic restart"]
```

The two timers can overlap. The familiar sum of deferral + deadline + grace is a planning example when the scan occurs on the eligibility day and the installation finishes at the deadline. It is not a universal maximum elapsed time for every device.

### Autopatch reporting versus actual device behavior

Microsoft's target compliance date for automatically approved quality updates is calculated from release date + cloud quality deferral + configured client deadline. For manual approvals, it is approval date + client deadline. That service target is not the actual device restart deadline and does not include the grace timer in this calculation. Keep reporting targets, detection, installation, restart pending and successful completion separate.

## 3. Patch Tuesday in local time

Microsoft normally publishes the monthly Windows security release on the second Tuesday of the month at **10:00 AM US Pacific time** (PST/PDT). The corresponding local time depends on geography and daylight saving time.

| Region / example city | Usual local publication time | Typical first office-hours opportunity for Ring1 |
|---|---|---|
| Seattle (Pacific) | Tuesday 10:00 | Tuesday |
| New York (Eastern) | Tuesday 13:00 | Tuesday |
| London | Tuesday 17:00–18:00 | Often Wednesday |
| Amsterdam / Berlin | Tuesday 18:00–19:00 | Often Wednesday |
| India (IST) | Tuesday 22:30–23:30 | Wednesday |
| Singapore | Wednesday 01:00–02:00 | Wednesday |
| Tokyo | Wednesday 02:00–03:00 | Wednesday |
| Sydney | Wednesday 03:00–05:00 | Wednesday |

The table shows normal time-zone conversions, not delivery guarantees. The UK and continental Europe generally see 18:00 and 19:00 respectively, except when US and European daylight saving transitions differ. Asia and Australia span multiple time zones; the examples do not describe the entire region.

An eligible Ring1 device that is connected on Tuesday evening in Europe may detect and install the release that same evening. A device switched off at the end of the working day will typically discover it after reconnecting and scanning on Wednesday. Night-shift staff, always-on devices and different working schedules can see another pattern. Office hours do not restrict update availability.

### Concrete example: Tuesday 8 December 2026

Assume a regular release at 10:00 PST on 8 December (18:00 UTC), equivalent to the following local times:

| City | Release time |
|---|---|
| Seattle | Tue 8 Dec, 10:00 PST |
| New York | Tue 8 Dec, 13:00 EST |
| London | Tue 8 Dec, 18:00 GMT |
| Berlin / Amsterdam | Tue 8 Dec, 19:00 CET |
| New Delhi | Tue 8 Dec, 23:30 IST |
| Singapore | Wed 9 Dec, 02:00 SGT |
| Tokyo | Wed 9 Dec, 03:00 JST |
| Sydney | Wed 9 Dec, 05:00 AEDT |

This is a worked calendar example using Microsoft's usual publication time, not evidence of the actual release or device scan time for that month. Do not hard-code these offsets throughout the year. OOB releases, drivers and other workloads have their own publication schedules.

## 4. Three active rings: typical office-hours scenario

All examples below use Berlin/Amsterdam local time (CET), the usual December publication time above, a restart-requiring Windows quality update, automatic approvals, and the assumed cloud deferrals of 0, 1 and 2 days. For illustration, devices are offline outside working hours, first discover the available update at 09:00 on the next working day and enter restart pending at 10:00. Assume elapsed 24-hour days in this example. Actual service offering and scan times can differ.

| Ring | Deferral | Deadline | Grace | Indicative eligibility day | Example detection |
|---|---:|---:|---:|---|---|
| Ring1 | 0 days | 1 day | 1 day | Tue evening | Wed 9 Dec 09:00 |
| Ring2 | 1 day | 1 day | 1 day | Wed evening | Thu 10 Dec 09:00 |
| Ring3 | 2 days | 1 day | 2 days | Thu evening | Fri 11 Dec 09:00 |

### Ring1 — Pilot (0 / 1 / 1)

```mermaid
flowchart LR
 A["Tue 8 Dec 19:00: release; no deferral"] --> B["Wed 9 Dec 09:00: first scan"]
 B --> C["Wed 9 Dec 10:00: restart pending"]
 B --> D["Thu 10 Dec 09:00: deadline ends"]
 C --> E["Thu 10 Dec 10:00: grace ends"]
 D --> F["Thu 10 Dec 10:00: effective deadline"]
 E --> F
```

If a restart is required, the user can restart or schedule an earlier restart. If still pending, Windows can enforce the restart when the later timer ends, including during work hours.

### Ring2 — Early adopters (1 / 1 / 1)

```mermaid
flowchart LR
 A["Tue 8 Dec 19:00: release"] --> B["Wed evening: 1-day deferral ends"]
 B --> C["Thu 10 Dec 09:00: first scan"]
 C --> D["Thu 10 Dec 10:00: restart pending"]
 C --> E["Fri 11 Dec 09:00: deadline ends"]
 D --> F["Fri 11 Dec 10:00: grace ends"]
 E --> G["Fri 11 Dec 10:00: effective deadline"]
 F --> G
```

The intended business validation opportunity starts after the update actually installs and, when needed, the device restarts. A one-day availability separation does not guarantee a full working day of completed validation.

### Ring3 — Production (2 / 1 / 2)

```mermaid
flowchart LR
 A["Tue 8 Dec 19:00: release"] --> B["Thu evening: 2-day deferral ends"]
 B --> C["Fri 11 Dec 09:00: first scan"]
 C --> D["Fri 11 Dec 10:00: restart pending"]
 C --> E["Sat 12 Dec 09:00: deadline ends"]
 D --> F["Sun 13 Dec 10:00: grace ends"]
 E --> G["Sun 13 Dec 10:00: calculated client threshold"]
 F --> G
```

This last timestamp is the illustrative client timer calculation, not a guarantee of Sunday restart. The device may restart earlier if allowed, be powered off over the weekend, or reach enforcement after reconnecting. Microsoft's group scheduling documentation also describes avoiding service-scheduled Sunday deadlines and moving them to Monday. Do not interpret that as a blanket exclusion of weekends from all client countdowns or as a guarantee against Sunday enforcement. Validate the actual generated schedules and client behavior.

### Compare installation timings

| Scenario | Scan discovery | Restart pending | Installation deadline ends | Grace ends | Calculated effective threshold |
|---|---|---|---|---|---|
| Ring1, installs in one hour | Wed 09:00 | Wed 10:00 | Thu 09:00 | Thu 10:00 | Thu 10:00 |
| Ring1, installs at deadline | Wed 09:00 | Thu 09:00 | Thu 09:00 | Fri 09:00 | Fri 09:00 |
| Ring2, installs in one hour | Thu 09:00 | Thu 10:00 | Fri 09:00 | Fri 10:00 | Fri 10:00 |
| Ring2, installs at deadline | Thu 09:00 | Fri 09:00 | Fri 09:00 | Sat 09:00 | Sat 09:00 |
| Ring3, installs in one hour | Fri 09:00 | Fri 10:00 | Sat 09:00 | Sun 10:00 | Sun 10:00 |
| Ring3, installs at deadline | Fri 09:00 | Sat 09:00 | Sat 09:00 | Mon 09:00 | Mon 09:00 |

Rows where installation finishes at the deadline assume the device is available then; the Saturday Ring3 installation requires weekend availability. These are client calculations, before any earlier restart, final notification handling, offline periods or service scheduling exceptions. Not every device will follow these times.

## 5. Device returns to work on Monday

Consider a Ring3 laptop that was offline from before the release until Monday 14 December. It has never discovered this update. The deferral has already elapsed; it does not wait a new two days after coming online.

| Event | Example local time |
|---|---|
| First discovery | Mon 14 Dec, 09:00 |
| Installation complete / restart pending | Mon 14 Dec, 10:00 |
| Installation deadline ends | Tue 15 Dec, 09:00 |
| Grace period ends | Wed 16 Dec, 10:00 |
| Calculated effective deadline | Wed 16 Dec, 10:00 |

If it installs only at its Tuesday installation deadline, the two-day grace ends Thursday at 09:00 instead. An earlier user-selected or permitted automatic restart remains possible.

**Different case:** A laptop that discovered the update on Friday, installed it and was switched off before restarting can already have an expired deadline when it returns on Monday. Do not assume the countdown restarts when the user returns. Windows can enforce a restart after reconnecting, subject to the applicable notification workflow.

## 6. Operational implications

Schedule first-wave monitoring around actual local working patterns. For an office-hours fleet in Europe, Wednesday is often the first meaningful Ring1 validation day, Thursday Ring2 and Friday Ring3 under the assumed deferrals. Record release time in UTC and convert using the device's actual time zone. Staff should report issues immediately after updating rather than wait until the next business day. The next ring can become eligible even while earlier devices are offline, installing or awaiting a restart. Automatic approvals are time-based, not health gates.

Check service reports and actual device status, especially before weekends. A seven-day planning target does not guarantee completion for offline or failed devices. No restart is required for a successful restart-free Hotpatch itself; separate updates can still require one.

## Microsoft references

- [Monthly security update publication schedule](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle)
- [Modern Windows 11 compliance deadlines](https://learn.microsoft.com/en-us/windows/deployment/update/wufb-compliancedeadlines)
- [Quality update policies at risk — deferral, deadline and grace](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/quality-update-policies-at-risk-report)
- [Autopatch quality update compliance date calculation and cloud deferrals](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview)
- [Autopatch group scheduling](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups)
- [Autopatch end-user experience](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-end-user-exp)
