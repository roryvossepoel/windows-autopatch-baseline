# 07 — Operations

[Home](../README.md)

## Monthly release lifecycle

| Phase | Operational responsibility |
|---|---|
| Before release | Check membership, readiness, policy conflicts and known issues. |
| Release day | Identify applicable OS/.NET releases, assess risk, confirm approvals. |
| Ring 1 | Verify installation, restart, sign-in and workplace health; actively review reports from participating IT staff. |
| Ring 2 | Review wider device population and failures; actively review reports from application administrators, functional administrators and key users about business applications and processes. |
| Ring 3 | Track production compliance, restart-pending state and stale devices. |
| After rollout | Document exceptions, failed installations, remediation and lessons learned. |

Automatic time-based promotion is not a health-based approval gate. If pilot validation fails, operators must act before the next ring becomes eligible. The one-day separation requires adequate monitoring and a clear escalation owner.

## Time-zone-aware monitoring

Monthly Windows security releases normally occur at 10:00 AM US Pacific time on the second Tuesday. For many European and Asian office-hours devices, Wednesday is the first practical Ring1 detection and installation opportunity. Under the assumed 0/1/2-day quality deferrals, Ring2 may follow on Thursday and Ring3 on Friday. Do not assume that previous rings have completed installation and restart when the next becomes eligible. Keep time-zone-aware monitoring coverage, an immediate reporting route, and a named decision owner, especially ahead of weekends. The service target compliance date is distinct from actual client restart enforcement. See [Deployment timelines](04-deployment-timelines.md).

## Feature update lifecycle

Keep the Autopatch group on an explicitly selected supported Windows target version. Review servicing support and application compatibility regularly and plan an upgrade before the target reaches end of support. For a new Windows version, use a custom Windows feature update release with the active rings and explicitly chosen rollout timing. Monitor readiness, safeguard holds, installation, restart and participant feedback. Update the group's minimum target only after the controlled rollout is complete. Raising the target in the group directly can make the upgrade available immediately to all eligible group members. See [Feature updates](09-other-update-workloads.md#feature-updates).

## Participant feedback

Invited Ring1 and Ring2 participants are expected to use their devices and normal applications after installation and any required restart, and report suspected regressions immediately via the agreed incident route. The update owner must actively monitor those reports and assess whether further rollout should be paused or otherwise mitigated. No report is not proof of successful validation. Track update installation and restart status as well as participant feedback. See [participation and communication](10-participation.md) for expectations and reusable invitations.

## Reporting

Track applicable/eligible devices separately from devices that installed successfully, devices pending restart, failures, not-ready devices, offline/stale devices and excluded devices. Record the report timestamp and denominator. Do not equate release approval with installation or installation with restart completion.

## Incident handling

Pause an affected release when supported. A pause prevents further offering but does not uninstall a release already installed. Determine whether an expedited release or early manual approval is appropriate for urgent vulnerabilities. Follow the emergency change process; document the scope and authorization. For rollback, review the KB and supported uninstall/recovery options before taking action. Never assume every cumulative update or hotpatch can be removed.

## Exceptions and ownership

Assign a named owner for vulnerability triage, rollout monitoring and incident decisions. Keep exceptions narrow, time-limited, documented and regularly reviewed. Maintain separate designs for shared devices, kiosks and reboot-sensitive workloads. Treat QMR as a recovery workflow, not a routine monthly deployment wave. The baseline uses automatic approval with zero deferral in all three active rings. Monitor published remediations and pause a problematic release if needed. No configured deferral does not guarantee immediate recovery.

Sources: [Quality update management](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview), [Windows release health](https://learn.microsoft.com/windows/release-health/).
