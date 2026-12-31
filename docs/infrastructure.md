# Infrastructure record

**Added December 31, 2026.** This is the current, verified record of the hardware and services I operate. It draws on my commissioning, maintenance and stabilization records dated December 13–26, 2026. Where a fact comes from an owner inventory rather than a live check, I say so. Network addresses, credentials, MAC addresses and tailnet identifiers are deliberately omitted; hostnames and roles are published because the cluster is mine to document.

**Status vocabulary used throughout:**

- **Production** — deployed, in service, with the evidence noted.
- **Experimental** — isolated test work that does not gate production behavior.
- **Planned** — designed or scheduled, not yet built.

## At a glance

| System | What it does | State |
|---|---|---|
| Pi-Core control cluster (4× Raspberry Pi 3B) | Coordination, agent bus, DNS filtering, shared SSH ingress | Production |
| Off-site observation Pi | Uptime Kuma, Beszel hub, external heartbeats | Production |
| EXO Mac cluster (4× M4 Pro, 96 GB) | Distributed inference over Thunderbolt 5 RDMA | Production; separate experiment window |
| RTX 5090 workstation | BasaltEngine production service; Strata on demand | Production |
| Dell Latitude 7420 Linux server | PostgreSQL, telemetry ingest, Grafana, Homarr, Command Center | Production |
| Hermes A2A network | Peer agents, coordinator registry, audit trail | Production |
| Command Center live visualization | Orchestration views beyond seeded fixtures | In development |
| Modular cluster enclosure | Self-contained portable rebuild of the cluster | Planned |

![Cluster and network architecture](../diagrams/pi-cluster-topology.svg)

## 1. Pi-Core control cluster

Four home Raspberry Pi 3 Model B nodes, commissioned as the Pi-Core cluster on December 13, 2026 (release baseline 1.0.2, idempotent deployment; pre-existing services preserved and re-verified). All four run Debian 13 (trixie), 64-bit (aarch64), and use wired Ethernet only — the Wi-Fi interface is disabled on every node. They connect through a dedicated five-port Ethernet switch, and each node holds a static DHCP lease keyed to its Ethernet address.

| Hostname | Role | Services |
|---|---|---|
| `pi-core-01` | Coordinator | Agent-bus coordinator/registry (tailnet-only), Pi-hole DNS, workstation power reports |
| `pi-core-02` | Gateway candidate A | Telemetry adjacency; offers an exit node |
| `pi-core-03` | Gateway candidate B | Networking and recovery duties |
| `pi-core-04` | Worker | Bounded compute tasks |

**Shared SSH ingress (live since December 13, 2026).** A shared virtual address floats between `pi-core-02` (master) and `pi-core-03` (backup) via Keepalived VRRP with unicast heartbeats and authentication; HAProxy maps fixed SSH frontends to each node. Measured takeover took about 6.9 seconds and return about 5.0 seconds; with both nodes unhealthy the behavior is deterministic — no split-brain. A DNS name for the virtual address is not configured; it is reached by address only.

**Maintenance state (December 13–14, 2026).** Rolling maintenance completed in owner-approved waves: zero pending upgrades and zero failed systemd units across all five Raspberry Pis; kernel 6.18.65+rpt-rpi-v8 on all four home nodes; Tailscale 1.106.5; Pi-hole Core v6.6 / Web v6.6.1 / FTL v6.9. An unplanned all-node reboot on December 15 passed post-reboot verification: SSH, hostnames, the virtual ingress, keepalived/HAProxy activity and the agent-bus message chain (86 messages intact) all checked out.

**Administration.** Each node is administered with dedicated per-node SSH keys, plus a separate recovery key path held off the primary workstation. The Dell server's Ansible key is authorized on all four nodes.

**Physical build.** The nodes live in a 3D-printed four-tier rack enclosure I adapted and modified in Autodesk Fusion 360 and printed on a four-toolhead Snapmaker U1 in PLA+. See [cluster hardware and bill of materials](pi-cluster-hardware.md) and the [photo gallery](photo-gallery.md). A [modular redesign](modular-enclosure-design.md) that integrates the switch and power distribution into one self-contained unit is planned.

## 2. Off-site observation node

A fifth Raspberry Pi 3B operates independently of the home cluster, off-site. It never joins the cluster, the quorum, the virtual ingress or the DNS. It runs:

- **Uptime Kuma 2.5.13** — 45 monitors in 8 groups with 6 tags, all up at build verification (December 13, 2026). Coverage: cluster reachability and SSH, the virtual ingress frontends, A2A endpoints, the EXO cluster, the RTX 5090 workstation, the Dell server, the observer itself, and backup freshness. Virtual-ingress probes run from the Dell (the observer cannot reach the home LAN); each probe compares the remote host-key fingerprint against the commissioning record, so a changed identity reports down.
- **Beszel hub 0.21.2** — all four home nodes and the observer report to this hub (since December 13, 2026).
- **External heartbeats** — two independent Healthchecks.io checks (one for the host, one for the monitoring service) expect a push every five minutes with ten minutes of grace.

Operating rules I learned and applied: push-monitor staleness windows must exceed the feeder cadence by at least 1.5× (a 60-second window against a 65-second cadence caused chronic flapping; widening to 120 seconds stopped it), and notification delivery (Discord) is not yet configured — attaching it to groups rather than children will de-duplicate alerts by category.

## 3. EXO Mac cluster

Four Apple M4 Pro machines with 24 GB of unified memory each — **96 GB total** — networked over Thunderbolt 5 (three 120 Gb/s ports per machine) with RDMA (macOS 26.2+). The coordinator node additionally runs the web front end and an A2A agent.

**Serving configuration (model of record, December 20, 2026).** `lmstudio-community/Qwen3.8-27B-MLX-4bit` as a 4-node tensor instance (worldSize 4) over the Thunderbolt RDMA mesh, running in exo offline mode (pre-staged models only). Production context budget: 65,536 tokens. Concurrency is capped at one request; excess requests queue in the runner batch queue (measured: a queued pair's second latency ≈ 2× the first).

**Verified benchmarks.**

| Measurement | Result | Date / conditions |
|---|---|---|
| Head-to-head, Qwen3.8-27B 4-bit vs 6-bit | 43 vs 33 tok/s, quality tied → 4-bit kept, 6-bit staged as rollback | December 20, 2026 overnight |
| Long-context ladder (clean state) | 65,167 tok / 262.5 s · 98,091 / 450.6 s · 130,645 / 630.3 s — all pass | December 20, 2026 |
| Serial reference median | 45.032 tok/s | December 13, 2026 ([measurements](measurements.md)) |
| 4-node steady state (pre-stabilization) | ≈ 12.5 tok/s | November 13, 2026 (historical) |

The ladder figures are clean-state capacity with patient clients, not a standing mixed-load budget.

**Stability work (root cause proven December 20, 2026).** The instability era traced to client abandonment mid-prefill: a disconnecting client made exo fail the runner, which shut down and respawned the whole 4-node group (collateral 503s for 25–60 s). Request size was never the trigger — misaligned client/server deadlines firing during legitimate long prefills were. Fix: aligned timeouts across the agent clients and gateway (hour-scale request and stale timeouts). A fleet-wide leak guard resets all four nodes on runner leaks (the exo master can be any worker, so a gateway-only reset was insufficient); self-heal verified live. Every node was also verified fully controllable remotely after a power loss or reboot — auto-login, key-only SSH, sleep disabled, auto-restart — via a hands-free reboot test on all four (November 13, 2026).

**Experimental (separate window).** The memory-admission study keeps its second test window isolated from production ([memory admission](memory-admission.md)). Scale-out planning (8 and 20 nodes; ring vs hub topologies; power and thermal budgeting) is documented in my operations notes but not executed.

## 4. RTX 5090 inference workstation

Verified system profile (September 19, 2026):

| Component | Specification |
|---|---|
| OS | Windows 11 Pro |
| CPU | AMD Ryzen 9 9950X3D (16 cores / 32 threads) |
| GPU | NVIDIA GeForce RTX 5090, 32 GB (Gigabyte OC variant; 600 W power cap observed) |
| Motherboard | ASUS ProArt X870E-Creator WiFi (10 GbE) |
| Memory | 96 GB DDR5-6000 (2 × 48 GB) |
| Storage | WD_BLACK SN850X 2 TB (system) + Seagate 8 TB HDD (backups) |
| PSU / chassis | be quiet! 1500 W Platinum / HYTE Y70 |

**Basalt (production engine).** Basalt v0.7.3 serves `Qwen4-35B-A3B-NVFP4.basalt` through an OpenAI-compatible API. Since the December 19 migration it runs as a dedicated Windows service (`BasaltEngine`) under a dedicated non-administrator account, with the application and Python runtime relocated to a protected machine-wide directory (verified running December 26, 2026). Model execution, the authenticated inference gateway and the lifecycle controller are independent services: two production controller restarts left both Basalt process identities and creation times unchanged. The [December 19 addendum](windows-inference-services.md) carries the full architecture, migration record and remaining acceptance items.

**Qualified performance.**

| Measurement | Result | Date / conditions |
|---|---|---|
| Qualification run, best decode (speculative, spec 6) | 487.8 tok/s mean vs 295.5 non-speculative | December 14, 2026 |
| Long-context processing | 1,019,259-token prompt processed (marker retrieval 0.917) | December 14, 2026 |
| Post-migration smoke test | 82 tokens in 222 ms (369.4 tok/s), 16/16 drafts accepted | December 19, 2026 |
| Live telemetry (TTFT / decode / cache hit / spec accept) | 0.53–0.72 s / 298.7–343.5 tok/s / 99.5–99.6 % / 57.5–69.8 % | December 15, 2026 |

Production configuration: speculative decoding spec 6 with KV cache in fp16, maximum context 1,048,576 tokens; the prior configuration is preserved untouched as a rollback target.

**Strata (on-demand engine).** Strata is a second local engine (profile `launch-ultra-1m`) that shares the Qwen4 tokenizer with Basalt — identical fixture bytes produce identical engine-reported prompt counts on both. The single RTX 5090 cannot serve both engines simultaneously, so Strata was stopped by me on December 14, 2026 for the engine-qualification maintenance window (GPU exclusivity with Basalt) and was not restarted as of December 15, 2026. Basalt is the production engine; Strata is available on demand.

## 5. Hermes A2A agent network

My Hermes agents run as A2A peers over the private overlay: the Mac development machine, the RTX 5090 workstation, and the EXO coordinator node. Design properties (all in the [project overview](../README.md)):

- Every peer must opt in, belong to the project and authenticate with a bearer token shared per pair; tokens live in machine-local configuration, never in this repository.
- A single coordinator on `pi-core-01` records receipts so retries can be reconciled; each thread keeps its session across turns. The agent-bus endpoint is tailnet-only.
- Inbound and outbound calls are audit-logged. The message chain survived the December 15 all-node reboot intact (86 messages verified).

## 6. Dell Linux server

A Dell Latitude 7420 laptop (verified live December 31, 2026: Ubuntu 26.04.1 LTS, Intel i7-1185G7, 14 GiB RAM) is my data and dashboard host — a laptop doing server duty:

- **PostgreSQL** — usage and telemetry storage.
- **Telemetry ingest** — a tailnet-only service that accepts usage events from the collectors and exposes only a health endpoint.
- **Grafana** — dashboards over the stored telemetry, including token usage and engine performance panels.
- **Homarr** — the private dashboard; see below.
- **Command Center** — the orchestration application; see below.
- **Battery portal** — reported operational; I make no continuous-availability guarantee for it (see [status](status.md)).
- **Ingress probes** — a scheduled probe script feeds the virtual-ingress and dashboard monitors into Uptime Kuma.

## 7. Dashboards and orchestration

**Homarr (production, acceptance items open).** The Homarr instance on the Dell aggregates my services. During the December 19 migration two widget definitions (model-engine and gateway controls) were imported after shortening them to fit the observed 512-character schema limit. Dashboard credentials/rendering, live stop/restart behavior and independent external-client confirmation remain acceptance items.

**Command Center (in development).** The synthetic task graph renders after direct seeding. The timed loader failed on nested batches, so the published view uses a seeded fixture; live conversation capture remains disabled pending qualified startup fixes and authorized live capture ([status](status.md)).

## 8. Telemetry, power and reporting

- **Token telemetry (R5).** Collectors on the RTX 5090 workstation and the Mac poll local engine metrics and spool JSONL events, which are posted to the Dell ingest service into PostgreSQL and rendered in Grafana. A December 15 flatline (stable per-bucket dedup keys silently dropped deltas) was fixed in collector v1.1.0: per-event idempotency keys, gap caps on failure paths, and a per-cycle heartbeat so an idle engine still reports fresh while a failed monitor goes stale.
- **Workstation power reports.** The RTX 5090 workstation generates power reports that are collected on `pi-core-01`.
- **Energy-aware scheduling.** My scheduler remains advisory; trace retrieval and physical energy measurements lack end-to-end acceptance ([status](status.md)). This is the honest state: reporting exists, qualification does not yet.

## 9. Networking and remote access

- **Home LAN.** The cluster uses a dedicated wired switch; nodes are wired-only. DHCP hands out static leases keyed to Ethernet addresses, and Pi-hole on `pi-core-01` provides DNS filtering.
- **Shared ingress.** The Keepalived/HAProxy virtual address gives me one fixed SSH entry point with measured failover (section 1).
- **Private overlay.** All remote management runs over Tailscale host-to-host paths. I do not expose SSH, RDP or dashboard ports to the public internet. The one deliberate public surface is the authenticated, rate-limited inference gateway on the workstation (inference only — see the [December 19 addendum](windows-inference-services.md)).
- **Off-site observation.** The independent observer (section 2) watches the fleet from outside the home network, with external heartbeats watching the watcher.

## 10. What is still open

Carried from [status](status.md) and the December records, so this document does not overstate anything:

1. Separate gateway boot-order test (VIP persistence through a full gateway outage).
2. Discord notification delivery drill (configuration is an owner action).
3. Automatic coordinator takeover and a qualified redundant domain name service — planned, not built.
4. Homarr widget credentials, rendering and destructive-action acceptance; live drain; independent external confirmation.
5. EXO agent tool-call reliability; the 156,000-token qualification window.
6. Command Center startup fix and authorized live capture.
7. End-to-end acceptance for physical energy measurements.
8. Hardware documentation gaps for the cluster build (exact switch/hub models, purchase records, print statistics) — tracked as pending in [pi-cluster-hardware.md](pi-cluster-hardware.md).
