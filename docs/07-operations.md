# 07 — Operations

[Home](../README.md)

## Monthly release lifecycle

| Phase | Operational responsibility |
|---|---|
| Before release | Check membership, readiness, policy conflicts and known issues. |
| Release day | Identify applicable OS/.NET releases, assess risk, confirm approvals. |
| Ring 1 | Verify installation, restart, sign-in and critical workload health on representative devices. |
| Ring 2 | Review wider device population and failures. |
| Ring 3 | Track production compliance, restart-pending state and stale devices. |
| After rollout | Document exceptions, failed installations, remediation and lessons learned. |

Automatic time-based promotion is not a health-based approval gate. If pilot validation fails, operators must act before the next ring becomes eligible. The one-day separation requires adequate monitoring and a clear escalation owner.

## Reporting

Track applicable/eligible devices separately from devices that installed successfully, devices pending restart, failures, not-ready devices, offline/stale devices and excluded devices. Record the report timestamp and denominator. Do not equate release approval with installation or installation with restart completion.

## Incident handling

Pause an affected release when supported. A pause prevents further offering but does not uninstall a release already installed. Determine whether an expedited release or early manual approval is appropriate for urgent vulnerabilities. Follow the emergency change process; document the scope and authorization. For rollback, review the KB and supported uninstall/recovery options before taking action. Never assume every cumulative update or hotpatch can be removed.

## Exceptions and ownership

Assign a named owner for vulnerability triage, rollout monitoring and incident decisions. Keep exceptions narrow, time-limited, documented and regularly reviewed. Maintain separate designs for shared devices, kiosks and reboot-sensitive workloads. Treat QMR as a recovery workflow.

Sources: [Quality update management](https://learn.microsoft.com/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview), [Windows release health](https://learn.microsoft.com/windows/release-health/).
