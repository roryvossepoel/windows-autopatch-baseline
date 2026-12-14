# 11 — Understanding update types

[Home](../README.md) · [Update ring settings](02-update-rings.md) · [Quality update policies](03-quality-update-policies.md) · [End-user experience](05-end-user-experience.md)

This chapter explains what Windows Autopatch manages, why the different updates exist, when they become available and what users experience. It describes Microsoft servicing behavior separately from the configuration choices in this baseline. QMR approval is a confirmed baseline design choice; the remaining detailed cloud quality approvals are pending confirmation; see [Quality update policies](03-quality-update-policies.md).

## Start here: three different concepts

- **Update workload:** what is serviced (Windows, .NET Framework, drivers, firmware, Microsoft 365 Apps or Microsoft Edge).
- **Release category:** why and when a release is published (monthly security, optional non-security preview, out-of-band security or out-of-band non-security).
- **Servicing method:** how an update is applied (for example, standard cumulative servicing or Hotpatch).

Hotpatch is not an extra monthly Windows update on top of the B release. It is an alternative servicing method for eligible devices. A feature update changes the Windows version; a quality update normally services the installed version.

```mermaid
flowchart TD
    A["Windows Autopatch"] --> Q["Quality updates"]
    A --> F["Feature updates"]
    A --> D["Driver and firmware updates"]
    A --> M["Microsoft 365 Apps updates"]
    A --> E["Microsoft Edge updates"]
    Q --> W["Windows OS servicing"]
    Q --> N["Supported .NET Framework servicing"]
    Q --> R["Quick machine recovery approvals"]
    W --> B["Monthly security (B)"]
    W --> P["Optional non-security preview (D)"]
    W --> O["Out-of-band releases"]
    B --> S["Standard cumulative update"]
    B --> H["Hotpatch servicing path on eligible devices"]
    H --> HB["Baseline: restart required"]
    H --> HP["Hotpatch: no OS restart for this update"]
```

The diagram is a conceptual map, not a claim that every device receives every release or that every category uses the same approval settings.

## Quick reference

| Update | Normal publication cadence | Windows restart required? | Main management surface |
|---|---|---|---|
| Monthly Windows security update (B), standard cumulative | Second Tuesday of each month | Normally yes | Quality update policy + update ring |
| Optional non-security preview (D) | Usually fourth week of month | Possible; check release notes | Quality update policy + update ring |
| Hotpatch baseline | Normally January, April, July, October; exceptions occur | Yes | Quality update policy with Hotpatch enabled + update ring |
| Hotpatch security release | Normally the other two months of each quarter | No, for the Hotpatch itself | Quality update policy with Hotpatch enabled |
| .NET Framework | Monthly security/preview releases when published, or OOB | Possible | Quality update policy for supported releases; client-side settings for .NET Framework 3.5 |
| Security out-of-band (OOB) | As needed | Depends on release | Quality update policy for supported releases + update ring |
| Non-security out-of-band (OOB) | As needed | Depends on release | Quality update policy for supported releases + update ring |
| Quick machine recovery (QMR) | When Microsoft provides a relevant recovery fix | Restart is part of recovery | Quality update policy approval + device recovery configuration |
| Windows feature update | Normally annual mainstream feature release; exceptions and device-specific releases are possible | Yes | Feature update policy + update ring |
| Driver and firmware updates | Whenever applicable OEM updates become available | Possible | Driver update policy + update ring |
| Microsoft 365 Apps | Monthly Enterprise Channel: second Tuesday of the month | Normally no; apps must close to finish updating | Microsoft 365 Apps update policies and Office servicing |
| Microsoft Edge | Stable major releases normally every two weeks as of Stable 152; security fixes as needed | Normally no; browser relaunch completes update | Edge Update policies and browser servicing |

A restart requirement is a property of the particular update and device state. Restart timing is a property of the effective client policy, update readiness and user/device activity. Always check the relevant KB, release notes and effective assignments.

Sources: [Windows release cycle](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle), [Windows 11 release information](https://learn.microsoft.com/windows/release-health/windows11-release-information), [Windows quality and .NET Framework updates](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/operate/windows-autopatch-wqu-overview), [Driver updates](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-driver-updates), [Microsoft 365 Apps](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-microsoft-365-apps-enterprise), [Edge release schedule](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-release-schedule).

## 1. Monthly Windows security update (B release)

**What it is:** The regular cumulative Windows OS release, containing vulnerability fixes and accumulated servicing improvements. It updates the installed Windows version rather than moving the device to a new annual feature version.

**When it appears:** Patch Tuesday, the second Tuesday of each month, normally at 10:00 AM Pacific time. For office-hour devices in much of Europe and Asia the first practical opportunity to detect the release is often Wednesday. See [Patch Tuesday in local time](04-deployment-timelines.md#3-patch-tuesday-in-local-time) for the time-zone table and examples. It is cumulative: a device can generally receive the latest applicable release without installing every earlier monthly cumulative release individually.

**How it is managed:** A cloud quality update policy controls approval and the release deferral for supported devices. The update ring determines client installation and restart behavior, including the deadline and grace period.

**What users experience:** Installation usually takes place in the background. Standard cumulative updates normally require a Windows restart to complete servicing. Users can receive restart notifications, schedule a restart when permitted, or be restarted when the effective deadline expires. See [End-user experience](05-end-user-experience.md).

**Baseline context:** The aim is rapid monthly security servicing across the three active rings. The final cloud approval values will be documented in the quality update policy matrix.

Reference: [Windows release cycle — monthly security updates](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle).

## 2. Optional non-security preview update (D release)

**What it is:** A production-quality preview of upcoming non-security fixes and improvements. It is not a Windows Insider build and does not change the annual Windows version. Its content can be included in the following monthly cumulative security release.

**When it appears:** Generally during the fourth week of the month, not on a guaranteed monthly date.

**How it is managed:** Treat the optional preview as a separate approval category. It can be reviewed and approved for a specific reason rather than routinely deploying it to every ring. Hotpatch-enabled devices do not receive non-security releases through the cloud quality update workflow while Hotpatch remains enabled.

**What users experience:** If a preview is installed, it can result in background servicing, a restart prompt and changed Windows behavior. A user does not need the optional preview just to remain current with monthly security releases.

**Baseline context:** Optional previews are intended to be controlled separately from security updates. The exact approval choice remains in the pending matrix.

References: [Windows release cycle](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle), [Quality update policy FAQ](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/operate/windows-autopatch-wqu-overview).

## 3. Hotpatch and Hotpatch baseline updates

**What it is:** Hotpatch applies eligible Windows security fixes to running components without a restart for that Hotpatch. The Hotpatch servicing path periodically needs a full cumulative baseline to bring devices to the required servicing level.

A **Hotpatch baseline update** is a Microsoft servicing term. It is not the same thing as this repository's recommended configuration baseline.

**Normal quarterly pattern:**

| Quarter | Baseline month — restart | Hotpatch months — no restart for the Hotpatch itself |
|---|---|---|
| Q1 | January | February, March |
| Q2 | April | May, June |
| Q3 | July | August, September |
| Q4 | October | November, December |

```mermaid
flowchart LR
    A["Month 1: baseline — restart"] --> B["Month 2: Hotpatch — no restart"]
    B --> C["Month 3: Hotpatch — no restart"]
    C --> D["Next quarter: baseline — restart"]
    classDef restart fill:#fff3d4,stroke:#b7791f,color:#333
    classDef hotpatch fill:#e0f2e9,stroke:#27805e,color:#333
    class A,D restart
    class B,C hotpatch
```

**Exceptions are important:** Microsoft may publish an additional baseline outside the usual quarterly pattern. For example, the published Windows 11 25H2 Hotpatch calendar identifies June 2026 and September 2026 as baseline months, rather than restart-free Hotpatch months. This is historical evidence, not a forecast of future extra baselines. Consult Microsoft's actual Hotpatch calendar for the relevant Windows version.

**How it is managed:** Enable Hotpatch in the quality update policy and ensure devices meet the current edition, licensing, Windows build, hardware and security prerequisites. Enabling the policy alone does not establish that every device is eligible or successfully following the Hotpatch path. Check actual device status. A device outside the Hotpatch path continues to require normal applicable servicing. Approved non-security releases do not reach Hotpatch-enabled devices through that workflow unless Hotpatch is disabled; doing so can affect the device's servicing path and restart behavior.

**What users experience:** An eligible device receiving a Hotpatch security release does not need to restart Windows for that release. A baseline update requires a restart. Separate .NET Framework, driver, firmware or feature updates can still require restarts in a Hotpatch month. Do not promise users only four restarts per year.

**Baseline context:** Hotpatch is enabled for all three active rings in the supplied quality policy overview. Eligibility and actual servicing behavior must still be validated.

References: [Windows release cycle — Hotpatch](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle), [Windows 11 Hotpatch calendar](https://learn.microsoft.com/windows/release-health/windows11-release-information), [Configure Hotpatch](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-hotpatch).

## 4. .NET Framework updates

**What they are:** Servicing fixes for the .NET Framework components used by Windows applications. A .NET Framework update is not the same as a Windows OS cumulative update, nor is it automatically an update to modern standalone .NET or ASP.NET Core runtimes.

**When they appear:** Security and non-security releases are published as needed through the monthly servicing cycle and, where necessary, out of band. Do not assume a separate .NET Framework update is published every month for every Windows version.

**How they are managed:**

| Component | Management |
|---|---|
| Supported Windows 11 .NET Framework releases | The same cloud quality update policy approval categories and deferrals as Windows OS releases; individual releases can be reviewed, approved and paused separately. |
| .NET Framework 3.5 | Outside cloud quality update approval management. Delivered separately using client-side Windows Update settings. |
| Standalone modern .NET runtimes and SDKs | Require their own servicing and inventory assessment; do not assume coverage by the Windows .NET Framework policy. |

The Windows 10 ESU scenario follows different .NET Framework servicing behavior and is outside this Windows 11 baseline.

**What users experience:** Usually background installation. A restart can be required depending on the release and affected components. It may be combined with a Windows restart or occur separately. Hotpatch for the Windows OS does not guarantee restart-free .NET Framework servicing.

Reference: [Windows quality updates and .NET Framework updates](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/operate/windows-autopatch-wqu-overview).

## 5. Out-of-band updates (OOB)

**What they are:** Releases outside the normal monthly schedule for an issue that needs exceptional servicing. OOB describes the timing of the release, not its security classification.

| Category | Purpose | Example scenario |
|---|---|---|
| Security OOB | Address a security vulnerability outside the normal release schedule | A vulnerability requires an urgent fix before the next Patch Tuesday. |
| Non-security OOB | Address an urgent reliability or functional issue | A recent update causes a serious problem in an important Windows function. |

**When they appear:** As required. There is no fixed weekly or monthly date.

**How they are managed:** Supported OOB releases have separate security and non-security approval categories in the quality update policy. Check the release's distribution channel, applicability and KB; not every OOB release is necessarily offered through the same channel. An administrator can approve an applicable automatically approved release before its normal deferral expires when necessary. Keep security and non-security approval decisions distinct.

**What users experience:** The update may appear outside the regular monthly update window. If a restart is required, the effective Windows update ring governs restart enforcement. An OOB release is not inherently restart-free or an automatically expedited deployment.

**Baseline context:** The exact security OOB and non-security OOB approval settings are still pending confirmation.

References: [Windows release cycle — OOB](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle), [Quality update policies](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/operate/windows-autopatch-wqu-overview).

## 6. Quick machine recovery (QMR)

**What it is:** A recovery capability for devices that repeatedly fail to start Windows. When a relevant Microsoft remediation is available, a device can use the Windows Recovery Environment (WinRE) and network connectivity to obtain and apply a fix. It is not a conventional monthly desktop update and does not prevent every boot failure.

**When it appears:** When Microsoft publishes a recovery remediation for an applicable boot-critical incident.

**How it is managed:** Two different controls are involved:

1. On Windows Autopatch-enrolled devices, the service automatically enables cloud remediation and automatic remediation. These settings take precedence over device-side Recovery CSP, GPO and script settings.
2. The cloud quality update policy controls approval and deferral of Microsoft-provided QMR fixes. Use approval or pause to control which remediations are delivered. A supplemental Recovery CSP is not required for these two enablement controls.

```mermaid
flowchart LR
    A["Repeated boot failure"] --> B["Windows Recovery Environment"]
    B --> C["Connect and look for remediation"]
    C --> D{"Applicable approved fix available?"}
    D -- Yes --> E["Download and apply fix"]
    E --> F["Restart and attempt Windows boot"]
    D -- No --> G["Retry or other recovery options"]
```

**What users experience:** An affected device is already unable to start normally. Recovery may be automatic or require user/IT intervention according to configuration and available network access. The device restarts after applying remediation; recovery is best effort, not guaranteed.

**Baseline context:** Automatically approve QMR updates with 0 days deferral in all three active rings. Recovery fixes should not wait for routine deployment waves. Applicability, recovery connectivity and the availability of a Microsoft remediation still determine recovery success. Verify WinRE separately; do not deploy competing Recovery CSP settings. Test boot-failure recovery in an isolated lab.

References: [Quick machine recovery](https://learn.microsoft.com/en-us/windows/configuration/quick-machine-recovery/), [QMR updates in Windows Autopatch](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/windows-autopatch-quick-machine-recovery-updates).

## 7. Windows feature updates

**What they are:** Releases that change the Windows feature version, for example an upgrade from Windows 11 24H2 to 25H2. They may introduce functionality, platform changes and a new servicing lifecycle. New features can also arrive through quality servicing without changing the annual feature version.

**When they appear:** The normal mainstream Windows 11 feature update cadence is annual. Release availability and device eligibility are not the same as an organization's chosen deployment date.

**How they are managed:** Feature update policies control the approved target version and release availability. The update ring controls the client deadline, grace period and restart behavior. This baseline retains a fixed approved target and uses separately planned feature update releases. It does not automatically advance to a newly published version.

**What users experience:** An upgrade can involve a longer installation and restart than routine monthly servicing; duration depends on the device and whether the release uses a small enablement package or a larger OS upgrade. Features and settings may change. Devices already on the approved version continue receiving quality updates.

**Baseline context:** Feature update management is enabled, with zero ring deferral and a fixed supported target (25H2 in the current reference configuration). See [feature update configuration](09-other-update-workloads.md#feature-updates) for the actual schedules and controlled rollout process.

References: [Windows release cycle](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle), [Configure feature update policies](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-feature-update-policy).

## 8. Driver and firmware updates

**What they are:** Updates to hardware software and, where published through Windows Update, firmware such as UEFI/BIOS. A driver connects Windows to a hardware component; firmware runs on or controls the hardware itself. These updates can contain security, stability or compatibility fixes.

**When they appear:** According to OEM releases and Windows Update applicability, not the Windows monthly security schedule. Automatic policy deferrals begin when the recommended update is added to the driver policy.

**How they are managed:** Driver update policies distinguish recommended updates from other updates. This baseline automatically approves recommended updates with the configured driver deferral. Other newly identified drivers require review and manual approval. Client installation and restart behavior is governed by Windows Update policy, with the shared quality/driver deadlines and grace periods in this baseline.

**What users experience:** A network adapter, display or peripheral may briefly reset during installation. A driver may need no restart, whereas some driver and firmware installations need a Windows restart. Firmware installation may show a manufacturer-specific update screen during restart. Never interrupt a firmware installation.

**Baseline context:** Driver updates are enabled. Ring1 and Ring2 both have a one-day deferral, and Ring3 has two days. The two early rings can therefore be offered the same recommended driver at the same time if it is added to both policies simultaneously. Do not assume a full day of pilot validation for every driver. Monitor OEM applicability, failures and user reports.

References: [Configure Windows driver update policies](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-driver-update-policy), [Manage Windows driver updates](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-driver-updates).

## 9. Microsoft 365 Apps updates

**What they are:** Office servicing for locally installed Microsoft 365 Apps, such as Word, Excel, PowerPoint and Outlook. Updates may contain features, security fixes and other improvements. They are separate from Windows OS cumulative updates and from Microsoft 365 cloud service changes.

**When they appear:** The Monthly Enterprise Channel normally receives its monthly release on the second Tuesday. Availability is gradually distributed by the Office content delivery service, so simultaneous offering to all devices is not guaranteed.

**How they are managed:** Autopatch enables the Monthly Enterprise Channel in this design. Office servicing uses the Office content delivery network and application-specific update policies. Windows quality update deadlines do not directly control Office app closure. Check for conflicts with existing Office update management.

**What users experience:** Applications generally download updates in the background. Open Office applications must close before servicing can finish. Depending on effective settings, a user can receive prompts to close the apps; a Windows restart is not normally required just for an Office update.

**Baseline context:** Monthly Enterprise Channel is the observed channel. The actual Office deferrals, deadlines and notification values have not yet been provided. Do not assume that they match the Windows quality update schedules.

Reference: [Microsoft 365 Apps in Windows Autopatch](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-microsoft-365-apps-enterprise).

## 10. Microsoft Edge updates

**What they are:** Browser releases containing feature changes, security patches and quality improvements. Microsoft Edge servicing is independent of the annual Windows version and monthly Windows cumulative update.

**When they appear:** As documented at the December 2026 reference review, Stable major releases moved to a two-week cadence starting with version 152. Security fixes may be released between major versions. Consult the current release schedule rather than assuming a permanent cadence.

**How they are managed:** Autopatch configures Edge's update channel. Edge Update policies and the browser's own update process determine installation and relaunch behavior. The Windows quality update deferral is not a substitute for Edge Update policy.

**What users experience:** The browser usually updates in the background, and a relaunch completes the update. Depending on effective policy, a user may receive a browser relaunch notification or enforced relaunch. A Windows restart is not normally required solely for Edge servicing.

**Baseline context:** All three active rings use Stable; there is no separate Beta pilot for devices in this design. Test remains unpopulated. See [Microsoft Edge configuration](09-other-update-workloads.md#microsoft-edge-updates).

References: [Microsoft Edge release schedule](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-release-schedule), [Microsoft Edge lifecycle](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-support-lifecycle).

## Which policy controls what?

| Management component | Primary responsibility | Does not establish |
|---|---|---|
| Autopatch group and deployment rings | Select devices and organize rollout populations | An identical release calendar for every workload |
| Windows cloud quality update policy | Approval and release availability of managed quality categories; Hotpatch and QMR approvals | The exact restart time or client recovery configuration |
| Windows update ring | Client update behavior, applicable deferrals, deadlines and restart settings | Approval of a newer Windows target version, Office app deadlines or Edge relaunch timing |
| Feature update policy | Approved Windows feature version and availability | Monthly Windows security approval |
| Driver update policy | Applicable driver/firmware approvals and availability | Guaranteed restart-free installation |
| Microsoft 365 Apps policies | Office channel and application servicing | Windows OS restart enforcement |
| Edge Update policies | Browser channel and browser update/relaunch behavior | Windows OS update approval |

Cloud quality policy deferrals take precedence over update-ring quality deferrals for supported managed releases. The ring's deadline and grace period remain relevant to the client-side enforcement of applicable restart-requiring Windows updates. Never add both quality deferrals together. See [update ring settings](02-update-rings.md) for the actual configuration.

## Key takeaways for administrators and end users

- A monthly security release and a feature-version upgrade are different operations.
- A Hotpatch month does not mean that no other update can require a restart.
- An optional preview is not the same as a non-security emergency fix.
- An OOB release is not necessarily a security release.
- Drivers, Office and Edge are not synchronized automatically to the Windows Patch Tuesday schedule merely because all workloads are managed in one Autopatch group.
- Approval, offering, installation and completion are separate events. In particular, an approved update is not evidence that a device has installed it and completed any required restart.
- The five enabled workloads do not constitute a complete application patching or vulnerability management solution. Other software, standalone runtimes, security intelligence and components outside the selected policies need appropriate management and monitoring.

[Back to the baseline](../README.md) · [Full Microsoft references](sources.md)
