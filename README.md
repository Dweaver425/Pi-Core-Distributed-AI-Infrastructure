# Pi-Core | Distributed Artificial Intelligence Infrastructure

**Dylan Weaver · Distributed systems, reliability engineering and local inference**

Pi-Core coordinates opt-in work between artificial intelligence agents, keeps four small control hosts individually reachable and measures inference across four Apple silicon machines. One design question connects the project. **How can an operator tell whether work is safe to retry?**

A gateway can answer a ping with no healthy listener. An agent can stop reporting after committing a task. A large prompt can spend ten minutes in prefill. Each case calls for a different recovery decision.

[Read the illustrated technical report](docs/PI_CORE_PORTFOLIO_TECHNICAL_REPORT.pdf) · [Inspect the benchmark notes](docs/measurements.md) · [Run the offline experiment](#run-the-offline-experiment)

![Five independent paths for access, delegation, usage, monitoring and inference](diagrams/architecture.svg)

## Engineering decisions

| Boundary | Implementation and tradeoff |
|---|---|
| Control | Four wired Raspberry Pi 3 Model B nodes, Debian 13, systemd and Ansible. Independent identities keep direct recovery possible. The workload did not justify Swarm or NATS on hosts with one gigabyte each. |
| Ingress | HAProxy maps one frontend to one Secure Shell destination. A Keepalived election moves the address. A failed listener now costs 60 priority points, enough to reverse the 150 versus 100 election. Existing sessions can drop. |
| Delegation | Hermes peers explicitly opt in. Per-peer authentication and project membership precede duplicate checks. Stable task receipts and persistent thread bindings allow reconciliation after a lost acknowledgement. The coordinator remains a single writer. |
| Data | A separate Dell tier hosts authenticated token ingestion, PostgreSQL, Grafana, Homarr and probes. The database stays on loopback. A full observer queue must never block task execution. |
| Observation | Independent Kuma checks and Beszel resource telemetry complement local host-key probes. Expected sleep is separated from actionable failures. A recurring check watches for hourly statistics conflicts. |
| Inference | Four M4 Pro machines with 24 gigabytes each use a Thunderbolt 5 remote direct memory access fabric for EXO tensor parallelism. Per-rank headroom limits usable context despite 96 gigabytes of nominal aggregate memory. |

## What the evidence supports

| Observation | Interpretation |
|---|---|
| 10 of 10 reported activation gates, approximately 6.9 seconds to take over and approximately 5.0 seconds to return | No dual owner observed during the controlled checks. Boot persistence still needs a reboot test. |
| 45.032 tokens per second reference, 42.838 after cooldown | Serial decode medians from 15 and nine requests respectively. The cooldown narrowly cleared the 5 percent threshold. |
| 601.68 seconds cold, 1.66 seconds warm | One 130,614-token prompt and one eligible repeat. A cache hit changes time to first delta far more than decode speed. |
| 133,492 input tokens accepted | Clean-window observation. Mixed-workload guidance remains at most 32 thousand tokens. The trial labeled 240 thousand tokens failed. |
| 12 of 12 completed at concurrency four | The later experimental admission build completed 3 of 12 and deferred nine. Its flat reserve can overcount shared activation memory. |

The December 13, 2026 review recomputed these inference results from saved records. Gateway timings come from the activation report. No live workload was started for publication.

![Live EXO topology with identifying names permanently obscured](screenshots/inference/mesh.png)

*Live EXO topology, December 13. The six physical links are distinct from the management network.*

## Monitoring and implementation

![Live Grafana view of usage, including a panel with no data](screenshots/dashboards/telemetry.png)

*Live Grafana overview. The empty inference panel is why the latency study uses independent benchmark records.*

A feeder once reported success while Kuma rejected heartbeats. Editing a monitor during an active hour invalidated the cached statistics and triggered a duplicate database key. The repair preserved heartbeat history, made the sender check the server response and verified the next hour boundary. [Gateway history](screenshots/monitoring/gateway.png) and [Domain Name System summary](screenshots/networking/dns.png) show separate service observations.

![Synthetic graph in the actual Command Center laboratory application](screenshots/orchestration/fixture.png)

*Fixture demonstration. The frozen viewer was seeded directly with synthetic events after its timed pump failed to unpack a nested batch. Live conversation capture remains disabled.*

## Run the offline experiment

Python 3.10 or later is sufficient. No packages, server, accounts or network access are required. From the repository root run

```sh
python demo.py examples/window.json
python -m unittest discover -s tests -v
```

Open the generated **replay.html** locally. Across five events, ownership moves from the primary to the backup and then back to the primary for the last three events while the selected destination stays node-3. Both failed proxies produce a refusal. Eight tests cover the earlier priority defect, recovery, input checks and fixed identity. Delete replay.html after use. The model evaluates converged priorities and does not simulate Virtual Router Redundancy Protocol timing or connect to a service.

[See the expected replay output](screenshots/networking/replay.png) · [Browse the synthetic input](examples/window.json) · [Inspect the tests](tests/test_demo.py)

## Method and attribution

Dylan Weaver directed the system requirements, deployment decisions, workload priorities and acceptance criteria. Hermes assisted development and experiments. Codex prepared this edition, checked artifacts, reran the frozen laboratory suites and authored the isolated replay. The engineering record connects requirements to use cases, static relationships, numbered communications and scenario checks. The private baseline rerun produced **137 passes and four skips**. Only the standalone replay suite ships here.

Next work includes testing gateway boot order, completing alert delivery and external heartbeat verification, resolving the trace-store configuration and calibrating admission across batch sizes. The experimental worktree has no production endorsement.

See [attribution and capture scope](docs/attribution.md), [security boundaries](SECURITY.md) and [revision notes](CHANGELOG.md).
