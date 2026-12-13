# 04 — Deployment timelines

[Home](../README.md)

Day 0 = update release. The following examples assume discovery on the eligibility day, installation at the one-day deadline, a required restart, and no earlier restart. These are illustrative elapsed days, not guaranteed calendar dates. Examples assume the cloud quality deferral matches the observed client deferral; cloud approval details are pending confirmation. Ring sizing does not change these timelines.

## Ring1 — Pilot

```mermaid
flowchart LR
 A[Day 0: offer and detection] --> B[Day 1: install, restart pending] --> C[Day 2: restart enforcement threshold]
```

## Ring2 — Early adopters

```mermaid
flowchart LR
 A[Day 0: release] --> B[Day 1: offer and detection] --> C[Day 2: install, restart pending] --> D[Day 3: restart enforcement threshold]
```

## Ring3 — Production

```mermaid
flowchart LR
 A[Day 0: release] --> B[Day 2: offer and detection] --> C[Day 3: install, restart pending] --> D[Day 5: restart enforcement threshold]
```

## Different client scenarios

| Scenario | Discovery | Restart pending | Deadline end | Grace end | Enforcement threshold |
|---|---:|---:|---:|---:|---:|
| Ring 1: immediate installation | D0 | D0 | D1 | D1 | D1 |
| Ring 2: immediate installation | D1 | D1 | D2 | D2 | D2 |
| Ring 3: immediate installation | D2 | D2 | D3 | D4 | D4 |
| Ring 3: installation at deadline | D2 | D3 | D3 | D5 | D5 |
| Ring 3: offline until Monday (D6), immediate installation | D6 | D6 | D7 | D8 | D8 |
| Ring 3: offline until Monday, next-day installation | D6 | D7 | D7 | D9 | D9 |

The Monday example assumes the device did not already discover the update. If it had discovered or installed it before going offline, the timer may already have started. Installation failures, sleep, lack of connectivity and pause actions can change the observed timing.

## Why the timers are not additive

The effective deadline is the later of discovery plus deadline and restart pending plus grace. The timers can overlap; 2 + 1 + 2 = 5 is only the illustrative Ring 3 scenario, not a guaranteed patch deadline for all devices. An automatic restart outside active hours can also occur earlier. The group wizard documents Sunday schedule handling; compare the generated policy with observed client behavior rather than assuming business-day countdowns.

Sources: [Compliance deadlines](https://learn.microsoft.com/windows/deployment/update/wufb-compliancedeadlines) and [Manage Autopatch groups](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-manage-autopatch-groups).
