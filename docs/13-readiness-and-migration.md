# 13 — Readiness and migration

[Home](../README.md) · [Implementation](06-implementation.md) · [Troubleshooting](14-troubleshooting.md)

This baseline targets standard, supported, Intune-managed Windows 11 information-worker devices. It is not a universal configuration for every Windows endpoint. Verify service entitlements, cloud availability and workload-specific prerequisites before assigning policies. The design is currently a draft, not a certified deployment package.

## Readiness checklist

| Area | Required check |
|---|---|
| Tenant and licensing | Confirm the Autopatch entitlement and capabilities for the tenant's subscription and cloud. Do not assume identical support in commercial, government or sovereign environments. |
| Identity and management | Intune enrolled; Microsoft Entra joined or hybrid joined. Entra registered-only devices are not supported for the cloud feature, quality and driver update policies. |
| OS | Supported Windows release, edition and architecture. Check lifecycle and feature eligibility. |
| Configuration Manager | If co-managed, verify Windows Update workload ownership and supported co-management configuration before moving the workload. |
| Diagnostics | Required Windows diagnostic data level and current Intune check-in; verify reporting and privacy requirements. |
| Services | Microsoft Account Sign-In Assistant must not be disabled. Assess Windows Update service health and applicable endpoint security restrictions. |
| Network | Validate Microsoft service endpoints, system-context connectivity, firewall/proxy/TLS behavior, VPN and regional connectivity. Use Microsoft's live endpoint references rather than a static copied allowlist. |
| Device state | Adequate free disk space, power and connectivity, no unresolved update failure or pending incompatible migration. |
| Hotpatch | Validate entitlement, supported build, current baseline and running VBS. Arm64 requires the documented CHPE restriction and restart for full Hotpatch support; review impact separately. Ineligible devices receive standard cumulative servicing. |
| Recovery | WinRE available, recovery connectivity and authorized BitLocker recovery access. Autopatch enables QMR cloud and automatic remediation; approval is governed by the quality policy. |

Microsoft references: [prerequisites](https://learn.microsoft.com/en-us/windows/deployment/update/deployment-service-prerequisites), [Intune update management](https://learn.microsoft.com/en-us/intune/device-updates/windows/), [network configuration](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/prepare/windows-autopatch-configure-network), [Hotpatch](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-hotpatch), [QMR](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-quick-machine-recovery-updates).

## Migration from existing management

1. Inventory all current policies and assignments: Intune update rings, cloud quality and feature policies, drivers, Settings Catalog, domain and local GPO, WSUS scan-source settings, Configuration Manager workloads, Office and Edge management.
2. Export current configuration and record intended policy owners. Identify devices targeted by overlapping or unsupported policies.
3. Build the new Autopatch group and use a representative migration pilot. Do not assume adding a new policy safely overrides an old policy.
4. Transition ownership in a controlled change. Remove incompatible legacy assignments or WSUS settings only after the new management path and rollback plan are ready. Autopatch expects Windows Update policies to be managed through Intune rather than GPO.
5. Verify enrollment, group membership, effective MDM settings, Windows Update scan source and a real update lifecycle before migrating more devices.
6. Expand gradually. Retain the original configuration and a documented recovery plan until the migration is accepted.

## Scope exceptions

Evaluate AVD/Windows 365 and other virtual desktops, persistent versus nonpersistent images, multi-session hosts, kiosks, shared or shift-based devices, restricted networks, Windows LTSC, Windows 10 ESU, servers and reboot-sensitive environments separately. Some may support portions of the service, but that does not make the information-worker schedule suitable. Do not include an exception automatically without a dedicated design and acceptance test.

## Policy ownership and effective settings

Cloud quality policies determine approval and deferral for supported releases; client rings still determine deadline and grace. Overlapping cloud quality policies can alter which release is approved. Verify exactly one intended cloud quality policy for each active ring. Inspect additional Settings Catalog policies rather than relying on conflict resolution. Check feature targets, driver approvals, Office and Edge policy ownership independently.

Use the [Autopatch readiness checker and management status report](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/windows-autopatch-update-readiness-overview) to identify readiness gaps and devices outside management. See [post-registration readiness](https://learn.microsoft.com/windows/deployment/windows-autopatch/deploy/windows-autopatch-post-reg-readiness-checks).
