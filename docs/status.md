# What I operate and what still needs testing

I use the December 13, 2026 maintenance and incident records, supplemented by the December 19 Windows inference migration record, for this assessment. A service can be installed and reachable while a particular recovery path still needs testing.

| Area | My assessment | Evidence and limits |
|---|---|---|
| Control cluster | Deployed | Four home Raspberry Pi nodes and an independent off-site observer. Three needed package changes. Two were already current. The final sweep showed zero outstanding upgrades and zero failed units on all five. |
| Gateway and private access | Deployed | HAProxy, Keepalived and Tailscale. The primary kept the address through maintenance. I still need a separate gateway boot-order test. |
| Agent coordination | Deployed | Persistent session bindings, coordinator and Hermes gateway. The firewall recovery checks stopped at authentication. |
| Monitoring | Deployed | Uptime Kuma, Beszel, three clean hourly regression runs and two external Healthchecks.io heartbeats. Discord delivery remains unverified. |
| Usage and dashboards | Deployed | PostgreSQL, Grafana, Homarr and the battery portal were reported operational. I have no continuous availability guarantee or whole-system wall measurement. |
| Inference | Deployed; lifecycle migration in progress | Four Apple machines running EXO and a separate NVIDIA inference workstation. Basalt now loads and generates under a dedicated service. EXO agent tool-call reliability remains open. The optional development endpoint can sleep. |
| Windows inference service separation | Deployed; live lifecycle verification ongoing | Protected runtime and local completion passed; both production controller restarts preserved engine identity. Hardened gateway and controller API verification passed as reported; both widget definitions imported. Widget credentials, rendering and destructive actions, live drain and independent external confirmation remain pending. [December 19 addendum](windows-inference-services.md) |
| Command Center and live visualization | In development | The synthetic graph renders after direct seeding. I still need to fix startup and qualify authorized live capture. |
| Scheduling, tracing and power | Awaiting qualification | My energy-aware scheduler remains advisory. Trace retrieval and physical energy measurements lack end-to-end acceptance. |
| Redundancy | Planned | I have no automatic coordinator takeover or qualified redundant domain name service. |
| Memory admission | Experimental | I keep the second test window separate from production. |

## How I monitor the observer

I enrolled two independent outbound checks for the off-site host and Uptime Kuma. They expect a heartbeat every five minutes with ten minutes of grace. The hourly statistics check covers a different failure, a recurring database conflict. I still need to demonstrate notification delivery and recovery during a controlled drill.

[Firewall incident](firewall-recovery.md) · [Memory experiments](memory-admission.md) · [Project overview](../README.md)

## My development priorities

[See the nine next steps, from restoring service to testing a context of 156,000 tokens.](../README.md#my-development-priorities)
