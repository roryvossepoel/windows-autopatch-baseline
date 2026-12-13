# 05 — End-user experience

[Home](../README.md)

Updates are installed automatically. Employees do not need to start monthly security updates manually. A restart is not always necessary. When needed, Windows provides opportunities to restart before enforcement.

```mermaid
flowchart TD
 A[Background download and install] --> B{Restart needed?}
 B -->|No| C[Update complete]
 B -->|Yes| D[Restart pending]
 D --> E{Restart before effective deadline?}
 E -->|Yes| C
 E -->|No| F[Final warning and enforced restart]
 F --> C
```

## Observed configuration

All rings use **Automatically install and restart**, **Not applicable** for install and restart option, and **Default notifications**. Detailed notification and early-restart/active-hours settings remain pending. The experiences below describe documented Windows behavior subject to the effective client policy, not validated observations.

## What employees experience

| Phase | Expected behavior | User action |
|---|---|---|
| Detection and download | Normally silent, with status visible in Windows Update. | Continue working. |
| Installation | Background installation; resource usage may increase. | Continue working. |
| Restart pending | Windows can show a restart toast with the deadline and available restart options. | Restart now, plan a time, or restart after active hours where offered. |
| Reminder | Further notifications may appear if sufficient time remains. | Save work and plan restart. |
| Approaching deadline | On Windows 11 23H2+, Microsoft documents a prominent warning 15 minutes before enforcement. | Restart, or reschedule only if permitted within remaining time. |
| Deadline exceeded | Mandatory restart notification. Rescheduling beyond the deadline is no longer offered; Microsoft documents a 15-minute window before forced restart. | Save work, restart now or acknowledge. |
| Completion | Device restarts and finishes update processing. | Sign in and resume work. |
| Hotpatch without restart | OS security fix applied without a restart prompt for that update. | Usually no action. |

## Notification preference: on versus off

Windows Update > Advanced options > **Notify me when a restart is required to finish updating** is user-controlled.

| Preference | Initial notification | Normal automatic restart |
|---|---|---|
| Off (default) | Pending-restart notifications generally suppressed during the first 24 hours. | May occur outside active hours during that interval. |
| On | Toast as soon as the device enters restart pending. | Normal automatic restart is blocked for 24 hours after the notification, then permitted outside active hours. |

Short deadline/grace settings may leave little room for reminders. For the one-day deadline in this baseline, the final warning can be the main noticeable event with notifications off. Do not promise that every user sees every notification or that everyone always has a full working day before restart. Windows version, policy, sign-in state, device availability and notification preference matter.

A signed-in user can receive a 15-minute warning before a scheduled restart. Active hours constrain ordinary automatic restarts but do not prevent enforcement after the effective deadline. Grace is not a guaranteed restart-free window if early reboot is enabled (effective flag still to be verified).

## Example employee communication

> Windows security updates install automatically. If a restart is required, Windows may ask you to restart or choose a convenient restart time. Save work regularly and restart when prompted. If the restart is postponed until the deadline, Windows can restart automatically even during working hours. Some updates do not need a restart. Devices that have been off for several days may receive updates after reconnecting.

## Screenshot evidence

The initial draft links to official Microsoft notification illustrations rather than inventing screenshots. See [Microsoft's restart notification examples](https://learn.microsoft.com/windows/deployment/update/wufb-compliancedeadlines#user-experience-for-restart-notifications-with-compliance-deadlines).

Before release 1.0, capture sanitized screenshots for:
- Windows Update restart-pending state.
- Initial restart toast, notification preference on and off.
- Restart scheduling dialog.
- Scheduled restart warning.
- Final 15-minute warning and mandatory restart dialog.
- Successful completion and compliant status.

Record the OS build, language, ring, policy values, notification setting and relative timestamps. See [validation](08-validation.md).

Sources: [Compliance deadlines and notifications](https://learn.microsoft.com/windows/deployment/update/wufb-compliancedeadlines), [Windows Update CSP configuration](https://learn.microsoft.com/windows/deployment/update/waas-wufb-csp-mdm), [Autopatch end-user experience](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-end-user-exp).
