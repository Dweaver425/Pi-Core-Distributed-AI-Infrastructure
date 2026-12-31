# Pi-Core | Distributed Artificial Intelligence Infrastructure

**Dylan Weaver · Distributed systems, reliability engineering and local inference**

I built Pi-Core to run large models on my own hardware and coordinate work between private agents. The hardest question turned out to be **when is it safe to retry?** A missing reply can mean a gateway is unreachable, a model is still processing a long prompt, or an agent finished the job and lost the acknowledgement. Each case calls for a different response.

**[Read all 79 pages on GitHub](docs/Full-Report.md)** · [Download the complete report](https://github.com/Dweaver425/Pi-Core-Distributed-AI-Infrastructure/raw/refs/heads/main/docs/Pi-Core-Portfolio.pdf) · [Run my offline example](#run-the-offline-experiment)

The full report includes a one-page guide, a [16-page technical report](docs/PI_CORE_PORTFOLIO_TECHNICAL_REPORT.pdf) and a [62-page engineering specification](docs/SWE_PROJECT_SPECIFICATION_AND_DESIGN_v2.1.pdf).

## What I built

I put the coordinator, dashboards and monitoring on separate hosts so I can still investigate a failure when part of the system goes down.

![How requests travel through Pi-Core](diagrams/architecture.svg)

- **Access.** Four Raspberry Pi nodes run Debian at home. I manage them with Ansible and systemd. HAProxy maps each port to a fixed destination, Keepalived moves the shared address, and direct Secure Shell access gives me a recovery path.
- **Agent coordination.** Each peer must opt in, belong to the project and authenticate. A single coordinator records receipts so retries can be reconciled. Each thread keeps its session across turns.
- **Storage and dashboards.** A Dell Linux server hosts PostgreSQL, authenticated usage collection, Grafana, Homarr and my battery portal.
- **Monitoring.** A fifth Raspberry Pi runs Uptime Kuma and Beszel off-site. Separate Healthchecks.io heartbeats tell me whether the host and the monitoring service are alive.
- **Inference.** I run Hermes and local models on an NVIDIA GeForce RTX 5090 workstation. EXO distributes work across four Apple M4 Pro machines over Thunderbolt 5. The optional M1 Max development machine can stay asleep.

## The physical build

The control cluster lives in a 3D-printed rack I designed in Autodesk Fusion 360 and printed on a Snapmaker U1 in PLA+: four Raspberry Pi 3 Model B nodes on a dedicated Ethernet switch and a portable power source. The switch's "Loop Prevention" marking is a networking feature, not part of power distribution.

<table>
<tr>
<td><img src="photos/rack-front.jpg" width="270" alt="Four-node cluster rack, front view"></td>
<td><img src="photos/rack-three-quarter.jpg" width="270" alt="Cluster rack, three-quarter view"></td>
<td><img src="photos/network-cabling.jpg" width="270" alt="Enclosure ventilation and network cabling"></td>
</tr>
<tr>
<td>Four-node rack, front: every tier powered, cabling exits right</td>
<td>Honeycomb ventilation, printed cradles, per-tier cable pass-throughs</td>
<td>Enclosure ventilation, USB and Ethernet runs, powered hub</td>
</tr>
</table>

[Cluster hardware and bill of materials](docs/pi-cluster-hardware.md) · [Photo gallery](docs/photo-gallery.md) · [Modular enclosure redesign — in progress](docs/modular-enclosure-design.md)

![Cluster and network architecture](diagrams/pi-cluster-topology.svg)

## Infrastructure at a glance

| System | State |
|---|---|
| Pi-Core control cluster (4× Raspberry Pi 3B) — coordination, agent bus, DNS filtering, shared SSH ingress | Production |
| Off-site observation Pi — Uptime Kuma, Beszel hub, external heartbeats | Production |
| EXO Mac cluster (4× M4 Pro, 96 GB unified memory, Thunderbolt 5 RDMA) | Production; separate experiment window |
| RTX 5090 workstation — BasaltEngine production service; Strata on demand | Production |
| Dell Linux server — PostgreSQL, telemetry ingest, Grafana, Homarr, Command Center | Production |
| Hermes A2A network — peer agents, coordinator registry, audit trail | Production |
| Command Center live visualization | In development |
| Modular cluster enclosure — self-contained portable rebuild | Planned |

The [infrastructure record](docs/infrastructure.md) carries the full detail — verified specifications, dated benchmarks and open items — and distinguishes production from experimental and planned work.

## December 19 engineering update

I separated the RTX 5090 model engine, inference gateway and controller into independent Windows services. The protected Basalt runtime uses a dedicated non-admin account. The model is loaded and a real local completion succeeded at 369.4 tokens/s on a short request. Two production controller restarts left the engine processes and their start times unchanged. The updated gateway passed authenticated local and public inference and streaming checks from the serving host; both Homarr widget definitions imported successfully. Dashboard credentials/rendering, live stop/restart and independent external-client confirmation remain acceptance items. EXO agent tool-call reliability also remains an open test item.

[Read the Windows inference service architecture, migration record and remaining checks](docs/windows-inference-services.md). The 79-page portfolio and screenshots retain their original December 13 evidence scope; this addendum records later work.

## What I measured

| Observation | What it tells me |
|---|---|
| Five nodes finished maintenance with zero pending upgrades and zero failed systemd units. | The coordinator returned in about two minutes. The gateway retained its owner during this window. |
| 43 of 45 monitors were up at the fleet sweep. All 45 were up after a separate firewall repair. | The two alarms came from one unreachable service and its group. I verified remote access and credential acceptance separately. |
| Gateway takeover took about 6.9 seconds and return took 5.0 seconds in an earlier drill. | I still plan for interrupted sessions and verify the destination after reconnecting. |
| Two controller restarts left both Basalt process identities and creation times unchanged. | Inference-engine lifecycle is independent of controller restarts in the observed production tests. |
| A short post-migration Basalt completion generated 82 tokens in 222 ms (369.4 tokens/s). | This confirms local inference after service migration, not matched performance equivalence or full-context qualification. |
| Median generation reached 45.032 tokens per second on the reference run and 42.838 after cooldown. | The cooldown narrowly met my five percent tolerance. |
| One 130,614-token input took 601.68 seconds to first output. A repeated prefix took 1.66 seconds. | I distinguish initial processing from generation speed when setting timeouts. |

[Read my firewall incident review](docs/firewall-recovery.md) · [Inspect the measurements](docs/measurements.md) · [Check implementation status](docs/status.md)

## What the interfaces show

![Uptime Kuma showing 45 monitors up](screenshots/monitoring/overview.png)

This overview was captured separately from the repair. I use the dated incident record to establish the recovery sequence. [Gateway history](screenshots/monitoring/gateway.png) · [Beszel fleet](screenshots/monitoring/systems.png) · [Domain filtering](screenshots/networking/dns.png)

![Grafana token telemetry and an empty performance panel](screenshots/dashboards/telemetry.png)

The performance panel was empty at capture time. My latency figures come from saved request records. [Homarr board](screenshots/dashboards/board.png) · [Battery portal](screenshots/dashboards/portal.png)

![Four-node EXO topology with host names removed](screenshots/inference/mesh.png)

The topology shows which machines joined the cluster. Measuring memory pressure, communication and throughput takes separate tests. [Read my experimental admission study](docs/memory-admission.md).

![Synthetic task graph in the Command Center application](screenshots/orchestration/fixture.png)

**Synthetic demonstration.** The timed loader failed to process nested batches, so I used a directly seeded fixture for this view. Live conversation capture remains disabled. [Synthetic token accounting](screenshots/orchestration/usage.png)

## Run the offline experiment

Python 3.10 or later is sufficient. No packages, server, accounts or network access are required. From the repository root run

```sh
python demo.py examples/window.json
python -m unittest discover -s tests -v
```

Open **replay.html** locally and watch the five events. The backup takes over on the second event. The primary owns the last three. The destination stays fixed at `node-3`, and requests fail when both proxies are down.

The replay evaluates priorities after they settle. It runs offline and leaves out Virtual Router Redundancy Protocol timing. Eight tests cover recovery, input validation, destination identity and an earlier priority bug. You can delete **replay.html** when you finish.

[See the expected replay output](screenshots/networking/replay.png) · [Browse the synthetic input](examples/window.json) · [Inspect the tests](tests/test_demo.py)

## How I verify changes

I connect each requirement to a use case, static relationships, numbered messages, an operation contract and a verification record. I keep failed checks and distinguish reported operations from tests I can reproduce offline. The four private suites returned **137 passes and four skips**. All eight tests for the example in this repository passed.

## My development priorities

The December 13 second test window remains an experimental workstream. My immediate Windows milestones are documented in the [December 19 service addendum](docs/windows-inference-services.md#next-steps). The earlier EXO development priorities remain:

1. **Restore stable service.** Finish the experiment, restore the production configuration and check service health.
2. **Track memory after cancellation.** Compare when the ledger releases a reservation with when the machine can use that memory again.
3. **Account for peak demand.** Compare predictions with brief memory spikes on every machine and use the highest demand when deciding whether a request fits.
4. **Decide when to retry.** Separate temporary shortages from requests that still won’t fit after memory recovers.
5. **Keep Hermes within its context limit** as conversations and tool results grow.
6. **Enforce the cache budget** on updates as well as new entries.
7. **Preserve useful prefixes.** Test whether a short match can evict unrelated entries.
8. **Coordinate eviction across machines.** Measure how pressure on one machine affects the rest of the group.
9. **Test a context of 156,000 tokens** with repeated, mixed and concurrent requests. Reliable operation at that length is still a goal.

## My role and assistance

I own the design decisions, scope, authorization and acceptance criteria. I used Hermes for implementation and experiments and Codex for documentation, evidence checks, offline test runs and the standalone replay. I disabled the specific firewall rule described in the incident review.

[Attribution and capture scope](docs/attribution.md) · [Security boundaries](SECURITY.md) · [Revision history](CHANGELOG.md)
