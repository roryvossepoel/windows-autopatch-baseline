# 12 — Microsoft guidance and additional Windows Update settings

[Home](../README.md) · [Update rings](02-update-rings.md) · [End-user experience](05-end-user-experience.md)

Reference review: 13 December 2026.

Use the current [Windows update compliance and user experience recommendations](https://learn.microsoft.com/en-us/windows/deployment/update/update-policies) together with the [Autopatch group policy recommendations](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-groups-policies). The older [Windows 10 Update Baseline](https://learn.microsoft.com/en-us/windows/deployment/update/update-baseline) is a historical Group Policy reference and is not the supported Windows 11 baseline. No historical toolkit is imported or deployed by this repository.

## Comparison with Microsoft guidance

Values below are days unless otherwise stated. The three active ring values are ordered Ring1 / Ring2 / Ring3.

| Setting | General Windows guidance | Autopatch guidance | This baseline |
|---|---|---|---|
| Quality deferral | Short evaluation period, at most 2–3 days | Under 3 | Client: 0 / 1 / 2; cloud values pending |
| Quality deadline | 1 | 0 or 1 | 1 / 1 / 1 |
| Quality grace | 2 | 1 or 2 | 1 / 1 / 2 |
| Feature deferral | 0 for rapid servicing | 0 | 0 / 0 / 0 |
| Feature deadline | 2 | 5 in example | 5 / 5 / 5 |
| Feature grace | 7 | 0 / 2 / 2 in Test/Ring1/Last example | 1 / 1 / 2 |
| Feature uninstall window | Not specified here | 30 in example | Pending confirmation |
| Auto restart before deadline | Allow | Yes | Effective setting pending |
| Notifications | Default | — | Default notifications |

The quality timing values fit the published Autopatch recommendations. The general Windows feature timing differs from the Autopatch example. Keep the agreed baseline values, rather than importing another policy over them. Microsoft recommends no more than seven days as an overall quality servicing planning target, not a guarantee of actual device restart timing. See [timelines](04-deployment-timelines.md).

Use current compliance deadline policies rather than legacy restart controls. Review power, connectivity, metered download and active hours settings with their policy owners. No additional values for these areas have been agreed.

## User access to Pause updates

**Confirmed baseline requirement:** users cannot pause routine Windows updates through Settings. This avoids individual users delaying security servicing for several days. IT can still pause a problematic release administratively.

| Configuration surface | Setting | Required value |
|---|---|---|
| Settings Catalog | Remove access to "Pause updates" feature | Enabled |
| Update ring | Option to pause Windows updates | Disable |
| Device CSP | Update/SetDisablePauseUXAccess | 1 |

A value of 0 allows the pause control. A value of 1 removes access. The control can be greyed out in Windows Update. Restart scheduling within the allowed deadline is a different function and remains available subject to the effective client policy.

Source: [Update CSP](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-update#setdisablepauseuxaccess).

## User access to Check for updates

**Baseline design choice:** keep manual scanning and installation of eligible updates available on personal managed workstations. Validate the effective client policy before declaring the setting deployed.

| Configuration surface | Setting | Required value |
|---|---|---|
| Settings Catalog | Remove access to use all Windows Update features | Disabled |
| Update ring | Option to check for Windows updates | Enable |
| Device CSP | Update/SetDisableUXWUAccess | 0 |

Value 1 removes user access to manual scanning, downloading and installation in the Windows Update interface. It does not stop automatic servicing. Microsoft describes blocking this access for shared devices where user actions cause disruption, and for WSUS scenarios. The ordinary information-worker baseline does not need to prevent a user from initiating an otherwise permitted update scan.

A scan is not an approval override. Cloud-managed releases remain governed by their approval and deferral policy; feature updates remain constrained by the applicable target policy. Validate manual scans against the effective policies on a pilot device. Optional updates and early feature rollouts are controlled separately, including by AllowOptionalContent; enabling manual scan access does not itself enable optional content. The proposed optional-content value is documented below and awaits confirmation.

Sources: [Update CSP](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-update#setdisableuxwuaccess), [Intune update ring settings](https://learn.microsoft.com/en-us/intune/device-updates/windows/ref-update-ring-settings), [device-type recommendations](https://learn.microsoft.com/en-us/windows/deployment/update/configure-policies-different-device-types), [quality update policies](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview).

## Additional policy recommendations — review before adoption

The following are proposed effective values for standard managed Windows 11 devices across Ring1, Ring2 and Ring3, not confirmed tenant settings or a claim that Microsoft mandates every value. Verify platform support, policy ownership and defaults before explicitly configuring them.

| Windows policy / Settings Catalog setting | Device CSP | Proposed effective value | Purpose |
|---|---|---|---|
| Allow Optional Content | Update/AllowOptionalContent | 0 — Don't receive optional updates | Prevent user selection of optional cumulative previews and accelerated optional feature delivery. Cloud release approval is separate. |
| Allow Temporary Enterprise Feature Control | Update/AllowTemporaryEnterpriseFeatureControl | 0 — Not allowed | Retain default commercial control over features shipped disabled through servicing. Not a blanket block on new features. |
| Disable safeguards for Feature Updates | Update/DisableWUfBSafeguards | 0 — Safeguards enabled | Retain protection against known feature-upgrade compatibility issues. |
| Manage Preview Builds | Update/ManagePreviewBuilds | 0 — Disable Preview builds | Keep active rings on production Windows builds. Use a separate, authorized Insider lab if needed. |
| No update notifications during active hours | Update/NoUpdateNotificationsDuringActiveHours | 0 — Disabled | Preserve visibility of relevant update notifications during working hours. |

Default behavior may already satisfy a recommendation; an explicit Settings Catalog setting is not always necessary. Do not duplicate settings owned by an Autopatch-generated ring. Review the current [Update CSP](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-update) and [MDM policy guidance](https://learn.microsoft.com/windows/deployment/update/waas-wufb-csp-mdm).

### Optional content and new features

AllowOptionalContent = 0 is the proposed default behavior. Values 1, 2 and 3 allow automatic optional content with CFRs, automatic optional cumulative updates without CFRs, or user selection respectively. CFR means controlled feature rollout. The latest-updates toggle in Settings is distinct from Check for updates. Cloud-managed releases still require cloud approval. Temporary enterprise feature control applies only to commercially controlled features shipped disabled through servicing. It does not prevent every feature change or replace feature target policies.

### Verify settings already owned by the update rings

| Setting | Effective target / review | CSP |
|---|---|---|
| Microsoft product updates | Allow; observed on and managed in supplied Windows UI, verify owner | Update/AllowMUUpdateService = 1 |
| Windows drivers | Allow; do not block recommended drivers approved by the driver policy | Update/ExcludeWUDriversInQualityUpdate = 0 |
| Feature update uninstall period | Proposed 30 days; disk space and rollback file availability still matter | Update/ConfigureFeatureUpdateUninstallPeriod |
| Auto reboot before deadline | Proposed Yes; effective quality and feature flags still to be verified | Update/ConfigureDeadlineNoAutoRebootForQualityUpdates and Update/ConfigureDeadlineNoAutoRebootForFeatureUpdates = 0 |
| Update notifications | Default; observed ring summary | Update/UpdateNotificationLevel = 0 |
| Active hours | Intelligent/dynamic where suitable; verify effective configuration | Review ActiveHoursStart, ActiveHoursEnd, ActiveHoursMaxRange |

Do not use legacy engaged-restart policies or obsolete restart-warning policies to create extra timers. Microsoft recommends current compliance deadline policies instead.

### User-controlled restart notification preference

The Windows Update > Advanced options toggle **Notify me when a restart is required to finish updating** is off by default. Microsoft explicitly states that it is user-controlled, not configurable by IT administrators. The supplied screenshot showed it off and available to the user. Off does not disable mandatory restart warnings. Keep Default notifications and explain the choice to users; see [end-user experience](05-end-user-experience.md). Do not use unsupported registry modifications to force the preference.

The separate **Get me up to date** toggle was shown off and unavailable by organization policy. The screenshot confirms the displayed state but not the responsible effective setting. Verify the policy owner before recording its CSP.

### Environment-dependent configuration

| Area | Guidance |
|---|---|
| Delivery Optimization | Design for office networks, VPN, remote and metered links; avoid a universal download mode without assessing network topology. |
| Power and sleep | Assess device availability, Modern Standby, energy policies and charging behavior; educate users to leave devices connected to power when appropriate. |
| Diagnostic data | Ensure the Required level and supported reporting prerequisites; review local privacy requirements. |
| Microsoft Account Sign-In Assistant | Ensure the service is not disabled; preserve supported service configuration. |
| QMR | Autopatch automatically enables cloud and automatic remediation on enrolled devices. Do not add a competing Recovery CSP to enable or disable them. Approve or pause remediations in the quality update policy. |
| Specialized workloads | Shared devices, kiosks, VDI, clinical and industrial workstations require a separate suitability assessment. |

See [readiness and migration](13-readiness-and-migration.md) and [Microsoft QMR guidance](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-quick-machine-recovery-updates).

## Policy ownership

Inspect the generated update rings before creating a supplementary device Settings Catalog profile. Only configure missing settings there. A second Intune policy with contradictory values can cause a conflict rather than reliably override a generated policy. Check existing GPOs and effective MDM settings. Assign to the intended managed device scope and validate on a pilot.

## Administrative pause

An administrator can suspend an individual approved cloud-managed quality release under Devices > Manage updates > Windows updates > Quality updates > Manage updates. Select the release, open Approved policies, select the appropriate policies and choose Pause. Re-approve to resume. Other approved releases remain eligible. Already installed updates are not uninstalled, and devices can take up to eight hours to process the pause instructions.

Source: [Windows quality update policies — pause a release](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview#pause-a-release).

No screenshots are embedded. Original Windows 11 captures and confirmation of the supplementary profile remain pending.
