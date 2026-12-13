---
title: Home
hide:
  - toc
---

# Windows Autopatch — The Ultimate Guide

<div class="guide-hero" markdown="1">

<span class="guide-kicker">INDEPENDENT COMMUNITY REFERENCE</span>

## Windows updates. Under control.

Understand Windows servicing, implement a practical baseline, and stay current with Microsoft. One place for administrators, architects, service desks and update owners.

**Baseline {{ BASELINE_VERSION }}** · Draft; full device validation pending.

[Explore the baseline](../README.md){ .md-button .md-button--primary }
[Start the implementation guide](../docs/13-readiness-and-migration.md){ .md-button }

</div>

## Start here

<div class="guide-grid" markdown="1">

<div class="guide-card" markdown="1">

### Understand

What is a quality update? How do Hotpatch, .NET Framework and OOB releases differ? When do deadlines and grace periods start?

[Understand update types](../docs/11-understanding-update-types.md) · [Timing and time zones](../docs/04-deployment-timelines.md)

</div>

<div class="guide-card" markdown="1">

### Implement

Build a controlled Windows Autopatch configuration with clear policy ownership, group membership and deployment settings.

[Architecture and groups](../docs/01-architecture.md) · [Quality update policies](../docs/03-quality-update-policies.md)

</div>

<div class="guide-card" markdown="1">

### Operate

Know what employees experience, how to monitor updates and when to investigate or pause a release.

[End-user experience](../docs/05-end-user-experience.md) · [Troubleshooting](../docs/14-troubleshooting.md)

</div>

<div class="guide-card" markdown="1">

### Stay current

Follow official Microsoft sources, assess changes and preserve validated configuration decisions.

[Microsoft documentation and blogs](../docs/sources.md) · [Maintenance](../docs/16-maintenance.md)

</div>

</div>

## A three-ring deployment strategy

<div class="guide-grid guide-rings" markdown="1">

<div class="guide-card ring-one" markdown="1">

### Ring1 — Pilot

Automatically selected devices and assigned IT workstations.

</div>

<div class="guide-card ring-two" markdown="1">

### Ring2 — Early adopters

Automatically selected devices and assigned business validation workstations.

</div>

<div class="guide-card ring-three" markdown="1">

### Ring3 — Production

The remaining dynamically distributed devices.

</div>

</div>

**Test and Last remain unused.** The dynamic percentages depend on fleet size and assigned devices; there is no universal split. [Read the group strategy](../docs/01-architecture.md).

## Reference material

| Topic | Guide |
|---|---|
| Update types and release cycles | [Understanding update types](../docs/11-understanding-update-types.md) |
| Exact effective settings | [Configuration overview](../README.md), [Update rings](../docs/02-update-rings.md), [Additional settings](../docs/12-additional-windows-update-settings.md) |
| End-user restart behavior | [User experience](../docs/05-end-user-experience.md) |
| Communications | [Participation email templates](../docs/10-participation.md) |
| Deployment readiness | [Implementation](../docs/06-implementation.md), [Validation](../docs/08-validation.md) |
| Change history | [Changelog](../CHANGELOG.md), [Publication roadmap](../docs/15-publication-roadmap.md) |

!!! note "Independent reference"
    This is not a Microsoft-endorsed standard. The guide currently documents an evolving draft configuration, not a fully validated deployment package. Review prerequisites, open validation items and Microsoft references before applying it. Original restart-notification screenshots and some detailed policy values are pending.

The English documentation is canonical. Future translations and interactive calculators are planned but not yet part of this initial site.
