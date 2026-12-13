# 14 — Troubleshooting and diagnostics

[Home](../README.md) · [Operations](07-operations.md) · [Readiness and migration](13-readiness-and-migration.md)

## Triage by failure stage

| Symptom | First checks |
|---|---|
| Device missing from Autopatch | Enrollment, join type, entitlement, source-group membership, registration/readiness, check-in |
| Update not offered | Applicability, policy approval, deferral, pause, conflicting policies, network, scan source; feature safeguard hold |
| Download not progressing | Network and proxy, power, storage, metered connection, Delivery Optimization |
| Installation fails | Exact KB and error code, Windows Update and servicing logs, prerequisites, known issues |
| Restart pending for a long time | First discovery, restart-pending time, effective deadline/grace, power, active hours and device availability |
| Hotpatch not offered | Eligibility, VBS running, current baseline, architecture prerequisites and actual assigned policy; standard cumulative fallback |
| Report disagrees with device | Last check-in, reporting latency, actual OS build and update history; pending restart versus completion |
| Boot failure | Authorized recovery process, BitLocker recovery access, WinRE availability, QMR approval; do not experiment on production endpoints |

## Read-only evidence collection

Run commands in an appropriate elevated PowerShell or Command Prompt as required. They inspect or collect data; they do not reset Windows Update or force installation.

```powershell
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' |
    Select-Object DisplayVersion, CurrentBuild, UBR, EditionID
dsregcmd /status
Get-WinEvent -LogName 'Microsoft-Windows-WindowsUpdateClient/Operational' -MaxEvents 100
Get-WindowsUpdateLog -LogPath "$env:TEMP\WindowsUpdate.log"
Get-CimInstance -Namespace root\Microsoft\Windows\DeviceGuard -ClassName Win32_DeviceGuard |
    Select-Object VirtualizationBasedSecurityStatus
reagentc /info
```

The VBS status is a device-readiness signal, not proof that a particular Hotpatch has installed. Inspect Settings > Windows Update > Advanced options > Configured update policies and the device's assigned Intune policies. For MDM policy failures, export the diagnostic report under Settings > Accounts > Access work or school > Info, or collect DeviceManagement-Enterprise-Diagnostic-Provider events. Preserve the actual error, timestamps and affected policy identifiers internally.

Do not upload raw tenant identifiers, user identities, device identifiers, recovery keys, network secrets or unsanitized diagnostic logs to GitHub. Avoid indiscriminate update-component resets, system clock changes, unsupported registry modifications or destructive remediation. Escalate according to the actual failure stage.

## Reporting and evidence

Use readiness reports, management status, quality/feature reports and applicable Hotpatch/driver reports. Track the full eligible fleet, not only devices with successful reports. Distinguish not ready, not targeted, not offered, pending restart, error, offline/stale, and completed. Record report time and freshness. A device installed without a required restart completed is not yet a completed servicing outcome.

References: [readiness](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/windows-autopatch-update-readiness-overview), [quality and feature update reports](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/operate/windows-autopatch-wqu-reports-overview), [Windows Update logs](https://learn.microsoft.com/en-us/windows/deployment/update/windows-update-logs), [MDM logs](https://learn.microsoft.com/en-us/windows/client-management/mdm/diagnose-mdm-failures-in-windows-10), [deployment troubleshooting](https://learn.microsoft.com/en-us/windows/deployment/update/deployment-service-troubleshoot), [Hotpatch troubleshooting](https://learn.microsoft.com/en-us/intune/device-updates/windows/configure-hotpatch).
