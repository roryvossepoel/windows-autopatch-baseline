# 10 — Participation and communication

[Home](../README.md)

## Purpose

The early deployment rings combine devices selected automatically by Windows Autopatch with deliberately assigned workstations. Invited participants help identify problems before updates reach the wider organization. Ring1 represents IT and workplace technology; Ring2 adds business application and process coverage.

| Ring | Recommended participants | Focus |
|---|---|---|
| Ring1 | Workplace engineers, service desk staff and other selected IT employees | Workplace functionality, sign-in, connectivity, peripherals and everyday applications |
| Ring2 | Application administrators, functional administrators, key users and business representatives | Important business applications and workflows during normal daily use |
| Ring3 | Remaining production devices | Standard production deployment |
| Test / Last | None | Unused in this baseline |

Participation is active: receiving updates early is not sufficient. Participants should use their workstations regularly, complete required restarts promptly, and report suspected update-related problems immediately. Routine daily work is the primary validation method; a formal monthly test campaign is not required by this baseline.

## Reporting and follow-up

Before inviting participants, identify the incident reporting route, contact person and update owner. Replace the placeholders in the templates below. Reports should identify the device, affected application or functionality, time of occurrence, symptoms, and available error details. Participants do not need to establish that an update caused the problem before reporting it.

The update owner should actively monitor feedback, investigate reported issues and determine whether the next deployment wave should be paused. Time-based rollout does not automatically stop because a participant reports a problem. Absence of reports does not establish that an update is healthy; monitor installation, restart and device readiness as well.

## Email template — Ring1: IT participation

**Subject: Invitation to participate in the Windows Update pilot group**

Hello everyone,

To deploy Windows updates quickly and in a controlled manner, we use several deployment rings within Windows Autopatch.

For the first deployment ring (Ring1), we would like a representative subset of the IT organization to participate alongside automatically selected workstations.

Participants receive Windows updates earlier than most of the organization. This helps identify potential issues before updates are deployed more widely.

**What is expected of participants?**

- Use your workstation regularly for your daily activities.
- Continue using your usual applications and workplace functionality.
- Complete requested restarts promptly.
- Immediately report any suspected issues or unusual behavior after an update via [incident reporting channel].

There is no expectation to carry out extensive monthly testing. The focus is on actively identifying and reporting issues during everyday work.

If you would like to participate, please contact [contact person or team] via [response channel].

Thank you for your contribution.

## Email template — Ring2: Business participation

**Subject: Invitation to participate in the Windows Update validation group**

Hello everyone,

To deploy Windows updates safely and in a controlled manner, we use several deployment rings within Windows Autopatch. This helps identify potential issues before updates reach most of the organization.

For the second deployment ring (Ring2), we are looking for participants from different parts of the organization, particularly application administrators, functional administrators and key users who regularly work with important business applications.

Participants receive Windows updates slightly earlier than most other employees.

**What is expected of participants?**

- Use your workstation regularly for your daily activities.
- Continue using your important applications and business workflows after an update.
- Complete requested restarts promptly.
- Immediately report any suspected issues or unusual behavior via [incident reporting channel].

Timely feedback is particularly important because the intervals between deployment rings are deliberately short. Early reports allow IT to investigate problems and, if necessary, pause the wider deployment.

There is no expectation to carry out extensive monthly testing. The focus is on actively identifying and reporting issues during normal daily work.

If you would like to participate, please contact [contact person or team] via [response channel] and indicate the applications or business processes you represent.

Thank you for your cooperation.
