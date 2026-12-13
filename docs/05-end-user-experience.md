# 05 — End-user experience

[Home](../README.md) · [Deployment timelines and timing definitions](04-deployment-timelines.md) · [Understanding update types](11-understanding-update-types.md)

This chapter describes the Windows 11 experience when a standard managed workstation receives an update. It explains what the employee sees, which restart options exist and when the organization can enforce a restart. The notification details below are based on Microsoft's Windows 11 23H2 and later documentation; actual appearance and timing depend on the Windows build, language, effective policies, user preference and device state.

## 1. Baseline configuration

All five rings are configured with:

| Setting | Value |
|---|---|
| Automatic update behavior | Automatically install and restart |
| Install and restart option | Not applicable |
| Notification | Default notifications |

Only Ring1, Ring2 and Ring3 contain devices.

The configured quality installation deadline is one day in all active rings. The grace period is one day for Ring1 and Ring2 and two days for Ring3. The detailed generated early-restart flag, active-hours configuration and notification detail dialog are not yet confirmed. Microsoft recommends allowing automatic restarts outside active hours; verify the effective setting rather than inferring it from the summary.

## 2. What happens when Windows receives an update?

```mermaid
flowchart TD
 A["Update becomes available and device detects it"] --> B["Windows downloads and installs in background"]
 B --> C{"Restart required?"}
 C -- No --> D["Update complete"]
 C -- Yes --> E["Restart pending: user can restart or schedule"]
 E --> F{"Restart before enforcement?"}
 F -- Yes --> D
 F -- No --> G["Effective deadline reached; mandatory warning"]
 G --> H["Windows enforces restart"]
 H --> D
```

| Stage | What the employee sees | Available action |
|---|---|---|
| Detection and download | Normally no interruption; progress may appear in Settings > Windows Update. | Continue working. |
| Background installation | Usually no action required. Resource usage can increase. | Continue working. |
| Restart pending | Windows Update shows that a restart is required. Depending on user preference, a notification appears immediately or later. | Restart now, choose a time, or allow a later restart where offered. |
| Scheduled restart | A signed-in user can receive a warning 15 minutes before the scheduled restart. | Save work; adjust schedule if still allowed. |
| Approaching the effective deadline | A prominent centered dialog can appear 15 minutes before enforcement. | Confirm, restart now or reschedule only within the allowed time. |
| Effective deadline passed | Mandatory restart dialog; on current Windows 11 Microsoft documents a 15-minute window before forced restart. | Save work immediately; restart now or acknowledge. No further postponement beyond the deadline. |
| Restart and completion | Windows may display update processing during the restart; the employee signs in again. | Resume work. |

If Windows receives a restart-free Hotpatch and no other restart-requiring update is pending, the restart branch is not entered for that Hotpatch.

## 3. How is a restart offered?

The normal pending-restart toast appears in the notification area. Depending on the time remaining, it may show the deadline and options to restart immediately, pick a restart time or allow a restart later that evening after active hours. Employees can also open Settings > Windows Update to inspect the pending restart and available scheduling options. The exact labels and available options can differ.

The following are **illustrative notification descriptions**, not screenshots or verbatim Windows UI text:

| Notification type | Illustrative message | What it means |
|---|---|---|
| Initial toast | A restart is required to finish installing updates. | The update is installed and needs a restart. Choose a convenient time while permitted. |
| Reminder | Restart your device before the update deadline. | Time is running out; schedule or complete the restart. |
| Scheduled restart warning | Your device will restart in 15 minutes. | A previously scheduled restart is approaching. Save work. |
| Approaching deadline | Restart soon to complete the update. | Windows is approaching mandatory enforcement. Limited options may remain. |
| Mandatory restart | Your organization requires your device to restart. | The effective deadline has expired. Further postponement is not available. |

Microsoft documents that centered restart dialogs remain visible until the user interacts with them. Acknowledging a mandatory dialog does not cancel the restart. If an attempted mandatory restart fails and the device is connected to power, the current Windows 11 documentation describes retries every five minutes.

See [Microsoft's restart notification documentation](https://learn.microsoft.com/en-us/windows/deployment/update/wufb-compliancedeadlines#user-experience-for-restart-notifications-with-compliance-deadlines) for the documented OS-specific experience.

### Real Windows 11 screen examples

> [!NOTE]
> The screenshots below are real, externally published Windows 11 examples. They illustrate the Windows interface, not the results of testing this baseline. The dates and organization-specific settings shown are not our configuration. One Settings example explicitly shows Windows 11 23H2; the exact builds of the other managed-device examples are not established. The scheduling example is from a general Windows 11 guide, not a managed-device compliance test. Images are referenced from their original hosts with source links, not copied into the repository. Their availability may depend on the source host.

#### 1. Update indicator in the system tray

![Windows Update taskbar icon with orange status indicator](https://it.cornell.edu/sites/default/files/itc-drupal10-images/windowsupdatesicon.png)

*Source: [Cornell IT — Update or Patch Your Cornell-Managed Computer](https://it.cornell.edu/endpoint-mgmt/update-cornell-managed-computer) (February 2025 screenshot).*

The update indicator gives users a way to open Windows Update. An icon is not the same as a modal restart warning and does not establish an exact restart deadline.

#### 2. Windows Update — restart required

![Windows 11 23H2 Windows Update page with a cumulative update pending restart and a Restart now button](https://it.cornell.edu/sites/default/files/styles/large/public/itc-drupal10-images/Update%20Selection%20R.png?itok=yTqCFzoC)

*Source: [Cornell IT](https://it.cornell.edu/endpoint-mgmt/update-cornell-managed-computer) (December 2024; Windows 11 23H2 cumulative update).*

The Settings page displays pending updates, the organization's restart requirement and the restart control. Users can inspect the status even if they missed a toast. The date shown is an example of a different organization's configuration.

#### 3. Initial restart notification (toast)

![Windows Update notification showing a restart deadline and Restart now, Pick a time and Restart tonight](https://it.cornell.edu/sites/default/files/styles/large/public/itc-drupal10-images/Windows%20Update%20Schedule.png?itok=0sLWH6zy)

*Source: [Cornell IT](https://it.cornell.edu/endpoint-mgmt/update-cornell-managed-computer) (February 2025 screenshot; exact Windows build not identified).*

This is a non-modal notification. Restart now completes the update immediately. Pick a time opens scheduling options. Restart tonight permits a later restart where offered. Which options appear depends on the time remaining, effective settings and device state. With the user restart-notification preference enabled, the initial toast is normally shown on entering restart pending; with it disabled, ordinary pending-restart notifications are delayed.

#### 4. Schedule a restart

![Windows 11 Schedule the restart dialog with day and time fields and Schedule restart and Cancel buttons](https://cdn.mos.cms.futurecdn.net/jv5VmR7Fw7rcBBLYXY7Mpc-970-80.jpg)

*Source: [Windows Central — How to configure active hours on Windows 11](https://www.windowscentral.com/how-configure-active-hours-windows-11) (screen shows March 2024; general Windows 11 UI, exact build not established).*

A user can select a day and time while the policy allows it. On a managed workstation the available choices are constrained by the effective restart deadline. The screenshot illustrates the control only; it does not demonstrate the allowed time range for this baseline.

#### 5. Deadline reminder / required restart dialog

![Managed Windows restart dialog with organization name, required restart time, Restart now and OK buttons](https://it.cornell.edu/sites/default/files/styles/large/public/itc-drupal10-images/Update%20Deadline%20Image%20lg.png?itok=tBTzZUbU)

*Source: [Cornell IT](https://it.cornell.edu/endpoint-mgmt/update-cornell-managed-computer) (June 2024 screenshot; exact Windows build not identified).*

This example shows a prominent organization-managed restart requirement with only Restart now and OK available. It illustrates how a late-stage warning differs from the initial toast. It does not establish whether the screenshot was taken before or after the client's effective deadline, or whether the countdown was exactly 15 minutes. Acknowledging a required restart warning does not cancel the required restart.

#### 6. Scheduled restart warning, final enforcement and completion

Microsoft documents the following distinct stages for Windows 11 23H2 and later:

- A warning 15 minutes before a user-scheduled restart, if the user is signed in.
- A centered warning 15 minutes before the effective deadline, with restart or rescheduling options where allowed.
- If restart is still pending after the effective deadline, a mandatory notification with a 15-minute window before enforcement. The user can acknowledge or restart immediately, but cannot postpone beyond the deadline.
- If mandatory restart fails and the device is connected to power, further attempts can occur every five minutes.

See [Microsoft Learn — restart notifications for Windows 11 23H2 and later](https://learn.microsoft.com/en-us/windows/deployment/update/wufb-compliancedeadlines#user-experience-for-restart-notifications-with-compliance-deadlines) and [Microsoft Learn — user notification preference](https://learn.microsoft.com/en-us/windows/deployment/update/waas-wufb-csp-mdm#end-user-settings-for-notifications). The old blue dialog screenshots from earlier Windows versions are intentionally not presented as current Windows 11 examples. Exact screenshots of these separate warning stages, the notification preference toggle, and update completion on the target Windows 11 25H2 build remain pending. See [capture checklist](assets/restart-notifications/README.md).

## 4. Notification preference: on versus off

There is a separate Windows user preference:

**Settings > Windows Update > Advanced options > Notify me when a restart is required to finish updating**

This is a user-controlled preference according to Microsoft, distinct from the IT-admin-controlled update notification policy. The baseline uses Default notifications. The user's preference therefore matters.

| Behavior | Preference off (default) | Preference on |
|---|---|---|
| First pending-restart notification | Normally suppressed for the first 24 hours | Toast when the device enters restart pending |
| Ordinary automatic restart during first 24 hours | May occur outside active hours, if permitted | Suppressed for 24 hours after the initial notification |
| After first 24 hours | Permitted automatic restart outside active hours; reminders as appropriate | Permitted automatic restart outside active hours; reminders as appropriate |
| One-day deadline | Microsoft documents a deadline notification and a final non-dismissible 15-minute warning if still pending | Initial toast, deadline reminder and final non-dismissible 15-minute warning if still pending |
| After effective deadline | Mandatory restart can occur | Mandatory restart can occur |

The 24-hour notification preference is not an additional grace timer and must not be added to the effective deadline. The documented suppression concerns ordinary automatic restarts; it does not provide unlimited postponement of an enforced restart. Short deadlines and grace periods leave less room for intermediate notifications. A successful early restart can prevent later notifications from ever appearing.

Encourage employees who prefer more advance notice to enable this preference. Do not represent it as a centrally applied baseline value or a guarantee of additional time beyond the effective deadline.

## 5. When does a restart become mandatory?

The installation deadline starts with the device's first discovery of the update, not when Microsoft releases it. The grace timer starts only after the update is installed and a restart is pending.

```text
effectiveDeadline = max(firstScanDiscovery + deadline,
                        restartPending + gracePeriod)
```

Before this threshold, Windows can restart in three ways:

- The employee chooses Restart now.
- The employee schedules a restart within the permitted time.
- Windows selects a suitable automatic restart outside active hours, if permitted by effective policy and user preference.

If the early-restart option is disabled, ordinary automatic restarts are held until the effective deadline; employee-initiated restarts remain possible. The actual configured flag is still pending confirmation in this baseline.

After the effective deadline expires, the update must be completed and Windows can enforce the restart regardless of active hours. On Windows 11 23H2 and later, Microsoft documents a prominent warning 15 minutes before the effective deadline and, if the restart is still pending after the deadline, a mandatory notification with a 15-minute countdown. Do not confuse these two stages or promise an exact restart minute.

Active hours reduce disruption from ordinary automatic restarts. They do not prevent mandatory restart enforcement. A grace period does not prohibit earlier permitted restarts.

## 6. Worked end-user example — Ring3

This is illustrative, using a European office-hours device. Assume a regular monthly security release on Tuesday evening, a two-day deferral, first discovery Friday at 09:00, successful installation at 10:00, one-day deadline and two-day grace.

| Time | Employee / device experience |
|---|---|
| Fri 09:00 | Windows detects the available update. |
| Fri 10:00 | Update is installed; restart pending. With the user preference on, a toast can appear now. With it off, normal restart notifications are initially suppressed. |
| Friday after work | A voluntary restart completes the update. An ordinary automatic restart may also occur if permitted and not suppressed by the user's preference. |
| Sat 09:00 | Calculated installation deadline ends; installation already finished. |
| Sun 10:00 | Calculated grace end and effective deadline if the device remains pending. Mandatory enforcement can occur if the device is available. |
| Monday return, if laptop was powered off | Windows may already be past the effective deadline and can enforce a restart when possible. A new grace period is not guaranteed. |

The full time-zone assumptions and late-returning laptop examples are in [Deployment timelines](04-deployment-timelines.md). These times are not a promise of service scheduling or actual notification delivery. Microsoft's Autopatch group scheduler documents Sunday deadline handling; client behavior must be validated independently.

## 7. Other update types and user impact

| Update | What employees usually experience |
|---|---|
| Standard monthly Windows security update | Background installation, usually followed by a Windows restart. |
| Hotpatch release | No Windows restart required for that update. |
| Hotpatch baseline | Windows restart required. |
| .NET Framework | Background servicing; may need a restart depending on the release. |
| OOB | May appear outside the regular monthly pattern; restart depends on the update. |
| Quick machine recovery | Recovery from a boot problem in WinRE, not a normal desktop update toast. |
| Feature update | Windows version upgrade, often a more noticeable installation/restart. |
| Driver / firmware | Possible brief hardware interruption and, for some releases, restart or firmware screen. |
| Microsoft 365 Apps | Office apps may need to close; normally no Windows restart just for Office. |
| Microsoft Edge | Browser relaunch completes an update; normally no Windows restart just for Edge. |

See [Understanding update types](11-understanding-update-types.md) for detailed explanations. Windows restart deadlines do not directly control Office app closure or Edge relaunch timing.

## 8. Example employee communication

> Windows security updates are installed automatically. If Windows requires a restart, please save your work and restart or choose a convenient time as soon as possible. If the restart is postponed until the mandatory deadline, Windows can restart the device even during working hours. You can enable restart notifications under Windows Update > Advanced options if you prefer more advance notice. Some updates do not need a restart. If your device has been switched off for several days, updates can be installed after you reconnect.

## 9. Screenshot evidence and validation

The external screenshots above provide real visual references; they are not validation evidence for this baseline. Before marking the guide validated, capture sanitized original screenshots on the target Windows build of:

- Windows Update restart-pending state and scheduling options.
- Initial restart toast with the notification preference enabled.
- Observed behavior with the preference disabled, including ordinary restart opportunities.
- Scheduled restart warning.
- Approaching-deadline dialog and mandatory restart notification.
- Successful completion and compliant status.

Store original test screenshots according to the [capture checklist](assets/restart-notifications/README.md). Record the OS build, language, local time zone, effective settings, first scan, restart pending, notification times and actual restart. Test both notification preferences and early automatic restart, active hours and expired deadline behavior separately. See [Validation](08-validation.md).

## Microsoft references

- [Windows 11 compliance deadlines and restart notifications](https://learn.microsoft.com/en-us/windows/deployment/update/wufb-compliancedeadlines)
- [Windows Update user notification preference and MDM settings](https://learn.microsoft.com/en-us/windows/deployment/update/waas-wufb-csp-mdm)
- [Policies for update compliance, activity and user experience](https://learn.microsoft.com/en-us/windows/deployment/update/update-policies)
- [Autopatch end-user experience](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-end-user-exp)
