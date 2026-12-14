# Why a working gateway was unreachable

I wanted agents on my private network to reach Hermes while unauthenticated requests remained denied. Uptime Kuma reported a timeout just after a Hermes update. The gateway still answered on the workstation. I treated local availability, remote reachability and authorization as three separate checks.

![The application update changed the Python path. An inbound block overrode the port allowance. A targeted change restored access.](../diagrams/firewall.svg)

## Incident timeline

I use Eastern time on December 13, 2026 throughout this timeline. The rolling maintenance log mixes time zones, so I use the order of recorded events for the recovery window.

| Event | Evidence I used |
|---|---|
| 20:09 | The updated application restarted under a version-specific Python executable path. |
| 20:11 | Uptime Kuma detected that remote agent communication had stopped. Local service discovery still returned a successful response. |
| 21:29 | I had authorized a controlled coordinator reboot. This was a separate event. The Windows outage was already in progress. |
| 21:51–21:57 | Five nodes had passed their system checks. The remote service and its monitoring group accounted for both outstanding alarms. |
| After the firewall change | The service recovered within one monitoring cycle. Its group followed, bringing the fleet to 45 of 45. |

## Diagnosis and decision

The firewall inspection identified two inbound Python block rules tied to the updated executable. The Transmission Control Protocol block took precedence over the existing port allowance. The local check bypassed the failing remote path, which explained the apparent contradiction.

I authorized the administrative change and disabled only the affected Transmission Control Protocol block. I left the User Datagram Protocol block enabled and kept unrelated policies intact. I did not create a broader permission.

## Recovery verification

| Requirement | Recorded result | What I concluded |
|---|---|---|
| Remote access | Both the off-site observer and the Dell server connected. | Two independent paths reached the service. |
| Application identity | The discovery response contained the expected Hermes identity. | The listener was the intended application. |
| Access control | An unauthenticated request received status 401. | The application still enforced authentication. |
| Peer credentials | All three configured credentials passed authentication. Each probe reached the application error for an unknown task. | I verified credential acceptance. I did not verify task submission, execution or completion. |
| Monitoring | Service and group recovered. All 45 monitors reported up. | This was a point-in-time recovery observation. |

## What I would change next

I use Tailscale access controls, a port-specific Windows Firewall allowance and application authentication. The current firewall allowance restricts remote addresses to the private overlay address range. It does not bind the rule to a named interface or individual peers. I am considering those narrower restrictions and an alert-only check for new blocking rules. None of those proposals is deployed.

I based this review on my maintenance log, firewall incident record and independent monitoring report. I excluded identifying details, raw logs and credentials. [Return to my project overview](../README.md)
