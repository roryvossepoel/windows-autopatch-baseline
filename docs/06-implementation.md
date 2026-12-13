# 06 — Implementation

[Home](../README.md)

Perform the first deployment in a lab or limited pilot. The baseline is documentation, not a deployment script.

## Prerequisites

- Confirm current Windows Autopatch licensing and tenant prerequisites, app-only authentication and device readiness.
- Inventory existing update rings, quality policies, expedited deployments, feature policies and GPO/CSP configurations.
- Prepare device-based source groups and a representative assigned pilot group. Avoid membership overlap.
- Record the original configuration and approval/rollback process.

## Autopatch group

1. Open Intune admin center > Tenant administration > Windows Autopatch > Autopatch groups.
2. Create or edit the intended standard information-worker group. Add three custom deployment rings. Retain the built-in Test and Last rings; validate the intended empty membership.
3. Select the dynamic source device groups and set the distribution to 5%, 15% and 80%. Add the assigned pilot device group to Ring 1. Check actual device counts.
4. Select Quality updates. Manage other update workloads separately; do not remove an existing feature update workload without a migration plan.
5. Select the Information worker release schedule preset and configure the values in [update rings](02-update-rings.md).
6. Confirm scope tags and create/save. Verify generated Entra groups, generated Intune update rings and device registration/readiness.

## Quality policies

1. Open Intune > Devices > Manage updates > Windows updates > Quality updates.
2. Create three Windows quality update policies using the [approval matrix](03-quality-update-policies.md).
3. Assign one policy to each corresponding generated Autopatch ring device group.
4. Verify no conflicting policy assignments and inspect actual approvals, release availability and client behavior.

Example naming: AP-Windows11-InformationWorker (Autopatch group), QUP-Windows11-Ring1-Pilot, QUP-Windows11-Ring2-EarlyAdopters, QUP-Windows11-Ring3-Production. Actual generated names vary; use group IDs when verifying assignments.

## Acceptance

Validate every test in [08 — Validation](08-validation.md) before calling the design production-ready. Never create competing update rings to override a service-managed policy without a documented supported method.

References: [Manage Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups), [Quality update policies](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview).
