# Microsoft references

[Home](../README.md)

Reference review: 2026-12-13. Microsoft documentation evolves; verify current portal behavior and supported releases before use.

- [Autopatch groups overview](https://learn.microsoft.com/windows/deployment/windows-autopatch/deploy/windows-autopatch-groups-overview)
- [Manage Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups)
- [Autopatch group policies](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-groups-policies)
- [Update ring settings](https://learn.microsoft.com/intune/device-updates/windows/ref-update-ring-settings)
- [Quality and .NET Framework updates](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview)
- [Compliance deadlines and user notifications](https://learn.microsoft.com/windows/deployment/update/wufb-compliancedeadlines)
- [Windows Update CSP configuration](https://learn.microsoft.com/windows/deployment/update/waas-wufb-csp-mdm)
- [Update CSP reference](https://learn.microsoft.com/windows/client-management/mdm/policy-csp-update)
- [Windows release cycle](https://learn.microsoft.com/windows/deployment/update/release-cycle)
- [Hotpatch configuration](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-hotpatch)
- [Quick machine recovery](https://learn.microsoft.com/windows/configuration/quick-machine-recovery)
- [Autopatch QMR approvals](https://learn.microsoft.com/windows/deployment/windows-autopatch/monitor/windows-autopatch-quick-machine-recovery-updates)
- [Windows release health](https://learn.microsoft.com/windows/release-health/)

- [Register devices with Autopatch groups — dynamic pool and rounding](https://learn.microsoft.com/windows/deployment/windows-autopatch/deploy/windows-autopatch-register-devices)

- [Configure Windows feature update policies](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-feature-update-policy)
- [Manage Windows feature updates](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-feature-updates)

## Additional release and workload references

- [Windows 11 release information and actual Hotpatch calendar](https://learn.microsoft.com/windows/release-health/windows11-release-information)
- [Configure Windows driver update policies](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-driver-update-policy)
- [Manage Windows driver updates](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-driver-updates)
- [Microsoft 365 Apps updates in Windows Autopatch](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-microsoft-365-apps-enterprise)
- [Microsoft Edge release schedule](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-release-schedule)
- [Microsoft Edge lifecycle](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-support-lifecycle)

## Timing, deadlines and user experience

- [Quality update policies at risk report](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/quality-update-policies-at-risk-report)
- [Policies for update compliance, activity and user experience](https://learn.microsoft.com/en-us/windows/deployment/update/update-policies)
- [Autopatch Windows quality update end-user experience](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-end-user-exp)

## Additional Windows Update policy guidance

- [Policies for update compliance, activity, and user experience](https://learn.microsoft.com/en-us/windows/deployment/update/update-policies)
- [Autopatch group policies](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-groups-policies)
- [Windows Update settings by device type](https://learn.microsoft.com/en-us/windows/deployment/update/configure-policies-different-device-types)
- [Update CSP — SetDisablePauseUXAccess](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-update#setdisablepauseuxaccess)
- [Update CSP — SetDisableUXWUAccess](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-update#setdisableuxwuaccess)
- [Legacy Update Baseline](https://learn.microsoft.com/en-us/windows/deployment/update/update-baseline) — Windows 10 reference, not a Windows 11 deployment baseline.

## Readiness, troubleshooting and recovery

- [Autopatch prerequisites](https://learn.microsoft.com/en-us/windows/deployment/update/deployment-service-prerequisites)
- [Intune Windows update management](https://learn.microsoft.com/en-us/intune/device-updates/windows/)
- [Autopatch network configuration](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/prepare/windows-autopatch-configure-network)
- [Autopatch update readiness](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/windows-autopatch-update-readiness-overview)
- [Post-registration readiness](https://learn.microsoft.com/windows/deployment/windows-autopatch/deploy/windows-autopatch-post-reg-readiness-checks)
- [QMR service-managed enablement](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-quick-machine-recovery-updates)
- [Windows Update logs](https://learn.microsoft.com/en-us/windows/deployment/update/windows-update-logs)
- [MDM diagnostic logs](https://learn.microsoft.com/en-us/windows/client-management/mdm/diagnose-mdm-failures-in-windows-10)
- [Autopatch deployment troubleshooting](https://learn.microsoft.com/en-us/windows/deployment/update/deployment-service-troubleshoot)
- [Quality and feature update reporting](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/operate/windows-autopatch-wqu-reports-overview)

## Official Microsoft product-team blogs

| Source | Relevance |
|---|---|
| [Windows IT Pro Blog](https://techcommunity.microsoft.com/category/windows/blog/windows-itpro-blog) | Autopatch, Windows servicing and enterprise Windows management |
| [Microsoft Intune Blog](https://techcommunity.microsoft.com/category/microsoftintune/blog/microsoftintuneblog) | Intune product announcements and management capabilities |
| [Intune Customer Success](https://techcommunity.microsoft.com/category/microsoftintune/blog/IntuneCustomerSuccess) | Technical guidance, support and rollout considerations |
| [Windows Experience Blog](https://blogs.windows.com/windowsexperience/) | Windows platform announcements relevant to servicing |
| [Microsoft Edge Blog](https://blogs.windows.com/msedgedev/) | Browser platform and enterprise management developments |

### Selected reading

| Microsoft article | Date | Why it matters |
|---|---|---|
| [Granular controls for multiple updates in Windows Autopatch](https://techcommunity.microsoft.com/blog/Windows-ITPro-blog/granular-controls-for-multiple-updates-in-windows-autopatch/4572668) | November 2026 | Explains quality approvals, cloud deferral precedence, .NET Framework and QMR controls. Relevant to the quality policy matrix. |
| [Configure Windows quality update experience during OOBE](https://techcommunity.microsoft.com/blog/windows-itpro-blog/configure-windows-quality-update-experience-during-oobe/4580795) | 10 December 2026 | Describes the new OOBE skip-timer policy. Candidate for separate provisioning guidance; not an approved baseline setting. |

## Ongoing monitoring entry points

- [Microsoft Intune What's new](https://learn.microsoft.com/en-us/intune/whats-new/)
- [Microsoft Intune In development](https://learn.microsoft.com/en-us/intune/whats-new/in-development)
- [Windows message center](https://learn.microsoft.com/en-us/windows/release-health/windows-message-center)
- [Microsoft Security Response Center Security Update Guide](https://msrc.microsoft.com/update-guide)
- [Microsoft 365 Apps update history](https://learn.microsoft.com/en-us/officeupdates/update-history-microsoft365-apps-by-date)
- [Microsoft Edge Stable release notes](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnote-stable-channel)

See [Maintenance and source monitoring](16-maintenance.md) for source review cadence and decision rules. A blog announcement is not, by itself, evidence of tenant availability or successful validation.
