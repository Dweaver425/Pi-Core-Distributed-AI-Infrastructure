# Pi-Core | Distributed Artificial Intelligence Infrastructure

**Dylan Weaver · Distributed systems, reliability engineering and local inference**

I built Pi-Core to coordinate work between private agents and run large models on hardware I manage. One question guides my design. **When is it safe to retry?** A gateway can answer locally while every remote request fails. An agent can commit work before its acknowledgement gets lost. A model can spend ten minutes processing a prompt before it sends the first token.

**[Read all 79 pages on GitHub](docs/Full-Report.md)** · [Download the complete report](https://github.com/Dweaver425/Pi-Core-Distributed-AI-Infrastructure/raw/refs/heads/main/docs/Pi-Core-Portfolio.pdf) · [Run my offline example](#run-the-offline-experiment)

I combined a one-page guide, my 16-page illustrated report and my 62-page engineering specification in one volume.

## What I built

I chose the host roles, defined the access and recovery requirements, authorized maintenance and set acceptance criteria for inference experiments. I keep the coordinator, dashboards and monitoring on separate hosts so I can investigate a failure while part of the system is unavailable.

![My control, persistence, monitoring and model execution paths](diagrams/architecture.svg)

| Layer | My design decisions |
|---|---|
| Access | I use Debian, Ansible and systemd on four home Raspberry Pi nodes. HAProxy maps each gateway port to one fixed destination. Keepalived moves the shared address. I retain direct Secure Shell access for recovery. |
| Agent coordination | I require explicit participation, project membership and peer authentication. I use stable receipts to reconcile retries and preserve a thread’s session across turns. The coordinator remains a single writer. |
| Persistence | I keep PostgreSQL and authenticated usage collection on a Dell Linux server alongside Grafana, Homarr and my battery portal. |
| Monitoring | I use Uptime Kuma and Beszel on a fifth, off-site Raspberry Pi. Two outbound Healthchecks.io heartbeats cover the host and monitoring service independently. |
| Inference | I run Hermes and local inference on an NVIDIA GeForce RTX 5090 workstation. I use EXO across four Apple M4 Pro machines connected by Thunderbolt 5. My M1 Max is an optional development endpoint that can stay asleep. |

## Results I can substantiate

| Observation | What it tells me |
|---|---|
| Five nodes finished maintenance with zero pending upgrades and zero failed systemd units. | The coordinator returned in about two minutes. The gateway retained its owner during this window. |
| 43 of 45 monitors were up at the fleet sweep. All 45 were up after a separate firewall repair. | The two alarms came from one unreachable service and its group. I verified remote access and credential acceptance separately. |
| Gateway takeover took about 6.9 seconds and return took 5.0 seconds in an earlier drill. | I still plan for interrupted sessions and verify the destination after reconnecting. |
| Median generation reached 45.032 tokens per second on the reference run and 42.838 after cooldown. | The cooldown narrowly met my five percent tolerance. |
| One 130,614-token input took 601.68 seconds to first output. A repeated prefix took 1.66 seconds. | I distinguish initial processing from generation speed when setting timeouts. |

[Read my firewall incident review](docs/firewall-recovery.md) · [Inspect the measurements](docs/measurements.md) · [Check implementation status](docs/status.md)

## What the interfaces show

![Uptime Kuma showing 45 monitors up](screenshots/monitoring/overview.png)

This overview was captured separately from the repair. I use the dated incident record to establish the recovery sequence. [Gateway history](screenshots/monitoring/gateway.png) · [Beszel fleet](screenshots/monitoring/systems.png) · [Domain filtering](screenshots/networking/dns.png)

![Grafana token telemetry and an empty performance panel](screenshots/dashboards/telemetry.png)

The performance panel was empty at capture time. My latency figures come from saved request records. [Homarr board](screenshots/dashboards/board.png) · [Battery portal](screenshots/dashboards/portal.png)

![Four-node EXO topology with host names removed](screenshots/inference/mesh.png)

I use the topology to check membership. I use separate tests for memory pressure, communication and throughput. [Read my experimental admission study](docs/memory-admission.md).

![Synthetic task graph in the Command Center application](screenshots/orchestration/fixture.png)

**Synthetic demonstration.** The timed loader failed to process nested batches, so I used a directly seeded fixture for this view. Live conversation capture remains disabled. [Synthetic token accounting](screenshots/orchestration/usage.png)

## Run the offline experiment

Python 3.10 or later is sufficient. No packages, server, accounts or network access are required. From the repository root run

```sh
python demo.py examples/window.json
python -m unittest discover -s tests -v
```

Open the generated **replay.html** locally. Across five events, ownership moves from the primary to the backup and then back to the primary for the last three events while the selected destination stays node-3. Both failed proxies produce a refusal. Eight tests cover the earlier priority defect, recovery, input checks and fixed identity. Delete replay.html after use. The model evaluates converged priorities and does not simulate Virtual Router Redundancy Protocol timing or connect to a service.

[See the expected replay output](screenshots/networking/replay.png) · [Browse the synthetic input](examples/window.json) · [Inspect the tests](tests/test_demo.py)

## How I verify changes

I connect each requirement to a use case, static relationships, numbered messages, an operation contract and a verification record. I keep failed checks and distinguish reported operations from tests I can reproduce offline. The four private suites returned **137 passes and four skips**. All eight tests for the example in this repository passed.

## My development priorities

My first priority is to finish the second experimental window and verify that stable production service has been restored. I have not marked restoration complete. Reliable operation at 156 thousand tokens remains a qualification goal.

| Priority | Workstream | My objective |
|---:|---|---|
| 1 | Complete the second test window | I will close the experiment, restore the stable production configuration and verify service health. |
| 2 | Memory after cancellation | I will measure how long memory stays unavailable after cancellation and compare it with the reservation ledger. |
| 3 | Peak memory during admission | I will compare predicted memory with short-lived peaks on every machine and account for the highest demand. |
| 4 | Temporary and structural refusals | I will distinguish a temporary shortage that warrants a retry from a request that cannot fit even after recovery. |
| 5 | Hermes context management | I will keep the gateway agent within its context budget as the conversation and tool results grow. |
| 6 | Cache budget enforcement | I will check that updates to existing entries respect the same memory budget as new entries. |
| 7 | Prefix eviction | I will test how to retain useful prefixes without evicting unrelated entries after a short match. |
| 8 | Distributed eviction | I will coordinate cache eviction across machines and measure how local pressure affects the group. |
| 9 | Integrated qualification | I will work toward reliable operation at 156 thousand tokens under repeated, mixed and concurrent requests. |


## My role and assistance

I own the design decisions, scope, authorization and acceptance criteria. I used Hermes for implementation and experiments and Codex for documentation, evidence checks, offline test runs and the standalone replay. I disabled the specific firewall rule described in the incident review.

[Attribution and capture scope](docs/attribution.md) · [Security boundaries](SECURITY.md) · [Revision history](CHANGELOG.md)
