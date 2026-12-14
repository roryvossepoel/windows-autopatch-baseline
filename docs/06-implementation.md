# 06 — Implementation

[Home](../README.md)

Perform the first deployment in a lab or limited pilot. The baseline is documentation, not a deployment script.

## Prerequisites

Complete the [readiness and migration checklist](13-readiness-and-migration.md) first. Use the [troubleshooting guide](14-troubleshooting.md) for diagnostic evidence.

- Confirm current Windows Autopatch licensing and tenant prerequisites, app-only authentication and device readiness.
- Inventory existing update rings, quality policies, expedited deployments, feature policies and GPO/CSP configurations.
- Prepare device-based source groups and two dedicated assigned groups containing selected IT workstations (Ring1) and business workstations (Ring2). Invite participants and agree on immediate issue reporting using the [participation guidance](10-participation.md). Avoid conflicting assignments across deployment rings or Autopatch groups; the same selected IT devices may also belong to the dynamic source group.
- Record the original configuration and approval/rollback process.

## Autopatch group

1. Open Intune admin center > Tenant administration > Windows Autopatch > Autopatch groups.
2. Create or edit the intended standard information-worker group. Add three custom deployment rings. Retain the built-in Test and Last rings, but do not use them: leave Assigned group set to None for both and confirm zero devices in each after registration. Do not allocate any dynamic distribution to them. Only Ring1, Ring2 and Ring3 are active.
3. Select the dynamic source device groups and calculate the percentages based on fleet size and representative pilot and wider-validation populations. See [ring sizing](01-architecture.md#size-dependent-ring-distribution). Keep dynamic distribution enabled for Ring1. In its Assigned group column, choose Add group to ring and select the dedicated IT device group. The selected IT devices supplement the dynamic allocation and are excluded from the dynamic pool. Repeat the assignment for Ring2 using the business device group while keeping dynamic distribution enabled. Verify both dynamic samples and both assigned populations; ensure each assigned device belongs to only one ring. See [recommended ring additions](01-architecture.md#recommended-ring-additions).
4. In **Update types**, leave Quality updates selected and enable Feature updates, Driver updates, Microsoft 365 apps updates and Microsoft Edge updates. All five update types are part of the recommended baseline. Under **Deployment settings > Feature updates**, select a fixed supported Windows target version (current reference: Windows 11, version 25H2). Do not advance it as part of routine quality servicing; use a custom Windows feature update release for a controlled upgrade and update the group's target after rollout completion. Under **Deployment settings > Driver updates**, select **Automatically approve** for each of the five rings. This applies to recommended drivers; other drivers can be reviewed and manually approved. Under **Microsoft Edge updates**, select **Stable** for Ring1, Ring2 and Ring3. Keep Test and Last empty. Review existing policies and migrate conflicting workloads in a controlled manner. See [other update workloads](09-other-update-workloads.md).
5. Configure the observed release schedule values in [update rings](02-update-rings.md). Verify the effective preset and detailed settings.
6. Confirm scope tags and create/save. Verify generated Entra groups, generated Intune update rings and device registration/readiness.

## Quality policies

1. Open Intune > Devices > Manage updates > Windows updates > Quality updates.
2. Create three Windows quality update policies using the [approval matrix](03-quality-update-policies.md). For Quick machine recovery updates, choose **Automatically approve** and **Make updates available after: 0 days** in all three. Other proposed approval values require review before deployment. An existing manual approval method cannot be changed in place; create a replacement policy and plan its assignments without conflicts.
3. Assign one policy to each corresponding generated Autopatch ring device group.
4. Verify no conflicting policy assignments and inspect actual approvals, release availability and client behavior.

Example naming: AP-Windows11-InformationWorker (Autopatch group), QUP-Windows11-Ring1-Pilot, QUP-Windows11-Ring2-EarlyAdopters, QUP-Windows11-Ring3-Production. Actual generated names vary; use group IDs when verifying assignments.

## Additional Windows Update settings

Verify the generated Autopatch policies and existing Settings Catalog/GPO profiles. Require `SetDisablePauseUXAccess = 1` for the managed workstation scope. If it is not already enforced, use a separate Settings Catalog profile. Avoid duplicate or contradictory policy ownership. Keep manual scan access available (`SetDisableUXWUAccess = 0`). Review the other proposed effective settings and validate ownership before configuring a separate profile. See [additional settings](12-additional-windows-update-settings.md).

## Acceptance

Validate every test in [08 — Validation](08-validation.md) before calling the design production-ready. Never create competing update rings to override a service-managed policy without a documented supported method.

References: [Manage Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups), [Quality update policies](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview).
