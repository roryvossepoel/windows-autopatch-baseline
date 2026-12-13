# Windows restart notification screenshots — validation evidence

[End-user experience](../../05-end-user-experience.md) · [Validation](../../08-validation.md)

This directory is reserved for original, sanitized screenshots captured on a test device with the baseline applied. The external visual references in the user experience guide are not local test evidence. No original screenshots have been captured or committed yet.

## Required captures

| ID | Suggested filename | Capture condition |
|---|---|---|
| S01 | 01-restart-pending.png | Windows Update page after a restart-requiring update finishes installing. |
| S02 | 02-taskbar-indicator.png | Pending restart indicator visible in the taskbar. |
| S03 | 03-initial-toast.png | Restart pending with the user notification preference on. |
| S04 | 04-notification-preference.png | Windows Update advanced options showing the notification preference. Record on/off test runs separately. |
| S05 | 05-schedule-restart.png | Date/time picker while scheduling is still allowed. |
| S06 | 06-scheduled-restart-warning.png | Signed-in user, 15 minutes before a user-scheduled restart. |
| S07 | 07-approaching-effective-deadline.png | Approximately 15 minutes before the effective deadline, restart still pending. |
| S08 | 08-mandatory-restart.png | Effective deadline passed, restart still pending; capture the final mandatory dialog and allowed buttons. |
| S09 | 09-update-complete.png | Windows Update or Update history after successful restart and completion. |

## Test procedure

Use an isolated, managed Windows 11 25H2 test device or VM, with no unsaved work. Use a standard restart-requiring quality update rather than a restart-free Hotpatch. Verify the applied ring and cloud quality policy first. Capture both preference states in separate test runs. A normal early restart can prevent later dialogs from appearing; do not treat an unobserved notification as a successful capture. Keep the device available and signed in for the relevant scenarios and document any actual deviations.

Record the following alongside each capture:

- Windows edition, version and full OS build; KB number and release type.
- Test ring, effective deferral, deadline, grace, automatic restart and notification settings.
- User notification preference and active hours.
- Local time zone and timestamps in UTC and local time: discovery, installation, restart pending, deadline, warning, actual restart.
- Exact visible buttons, whether postponement was still possible and any deviations.

Use English Windows UI for the initial documentation. Remove tenant identifiers, real user names, device identifiers, private notifications and unrelated personal data. Do not edit the substantive notification text or create synthetic screenshots. Include alternative text and a caption when adding the images to the guide. Record whether each capture is actual baseline evidence or an illustration; never mark it validated without a real observation.

After capture, embed the files in the end-user experience guide and update the validation record.
