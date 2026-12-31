# Pi-Core | My Distributed AI & Home Infrastructure Project

**Dylan Weaver — computer science student, builder, tinkerer**

Pi-Core is my personal distributed-AI and home-infrastructure project: a Raspberry Pi control cluster, an Apple Silicon inference cluster, an RTX 5090 workstation, and the monitoring and agent collaboration that tie them together. What started as running AI locally grew into interconnected infrastructure — including the 3D-printed enclosures that bring the hardware together.

| ![The four-node cluster rack](photos/rack-front.jpg) | ![Ventilation and cable pass-throughs](photos/rack-three-quarter.jpg) | ![Networking and power cabling](photos/network-cabling.jpg) |
|---|---|---|
| The four-node rack | Ventilation and pass-throughs | Networking and power |

Captions and processing: [photo gallery](docs/photo-gallery.md).

## Why I built it

I study computer science at William Paterson University (B.S. with a mathematics minor, May 2026; M.S. in progress; graduate assistant). Pi-Core is where I apply classroom concepts — distributed systems, networking, reliability engineering, local AI — to hardware I own and maintain myself.

The question that hooked me was **when is it safe to retry?** A missing reply can mean a down gateway, a model still thinking, or a lost acknowledgement. Answering it with receipts, heartbeats, and measured failover became the project. Designing and printing enclosures is just as fun.

## My infrastructure

![Cluster and network architecture](diagrams/pi-cluster-topology.svg)

Everything connects over a private Tailscale overlay; one authenticated inference gateway is the only public surface. **Five Raspberry Pis** (tailnet-verified December 31, 2026): a four-node home control cluster plus an independent off-site observer. Inference: four Apple M4 Pro laptops in an EXO cluster, plus my RTX 5090 workstation; a Dell Latitude 7420 laptop does server duty. Detail: [infrastructure record](docs/infrastructure.md).

## Raspberry Pi cluster and physical build

Four Raspberry Pi 3 Model B Rev 1.2 nodes (Debian 13, wired-only) live in a red-and-white PLA+ enclosure I print on my Snapmaker U1 — a four-toolhead FDM toolchanger — adapting and modifying the designs in Autodesk Fusion 360 rather than claiming full original authorship.

- **Networking:** five-port Ethernet switch from Micro Center — its "Loop Prevention" marking is a networking feature — plus per-node Ethernet cabling.
- **Power distribution:** a powered USB hub from Amazon (owner-confirmed; model pending).
- **High availability:** Keepalived and HAProxy float a shared SSH address between two nodes — measured failover ≈ 6.9 s, failback ≈ 5.0 s.
- **Next up:** a compact modular enclosure integrating nodes, switch, and power distribution into one self-contained assembly — [roadmap](docs/modular-enclosure-design.md) (in progress).

[Hardware and bill of materials](docs/pi-cluster-hardware.md) · [photo gallery](docs/photo-gallery.md)

## Local AI and distributed inference

- **EXO Mac cluster.** Four M4 Pro machines, 96 GB combined unified memory, tensor-parallel inference over Thunderbolt 5 RDMA (120 Gb/s theoretical per link — my published numbers are end-to-end inference throughput, not link bandwidth). Model of record: Qwen3.8-27B 4-bit, 4-node tensor, offline, one concurrent request, 65K-token budget.
- **RTX 5090 workstation.** Basalt serves Qwen4-35B-A3B (NVFP4) as a protected Windows service under a dedicated non-admin account; Strata is a second engine, on demand — the GPU serves one engine at a time. The December 19 migration split engine, gateway, and controller into independent services; two production controller restarts left the engine untouched.
- **Experiments stay separate.** The memory-admission study runs in its own test window ([details](docs/memory-admission.md)); nothing experimental is presented as production.

## Monitoring and agent collaboration

- **Fleet monitoring.** Uptime Kuma (45 monitors, 8 groups) and Beszel on the off-site Pi; external Healthchecks.io heartbeats; Grafana and PostgreSQL on the Dell; fleet-wide token and power telemetry.
- **Hermes A2A.** Agents talk peer-to-peer over the tailnet: bearer-token auth, a coordinator registry on the cluster, receipts for retry reconciliation, an audit log.
- **Dashboards.** Homarr aggregates the fleet; the Command Center orchestration app is in development (seeded fixtures for now).
- **Sandbox (in development, not production):** dashboards for my 3D-printing business, infrastructure power telemetry, and active A2A collaboration.

## Performance highlights

Verified numbers with conditions (full records: [measurements](docs/measurements.md), [infrastructure](docs/infrastructure.md)):

| Result | Conditions |
|---|---|
| ≈ 43 tok/s | 4-node EXO decode, Qwen3.8-27B 4-bit (Dec 20, 2026) |
| 487.8 tok/s mean decode | Basalt qualified speculative config, vs 295.5 non-speculative (Dec 14) |
| 130,645 tokens / 630.3 s | Long-context ladder pass, clean state (Dec 20, 2026) |
| ≈ 6.9 s / 5.0 s | Cluster VIP failover / failback, measured |

Short requests aren't long-context guarantees; the ladder is clean-state capacity, not a mixed-load budget.

## Future projects

### My development priorities

The nine engineering priorities from the December records — from restoring stable service to qualifying a 156,000-token context — are tracked in the [portfolio report](docs/Full-Report.md#page-17) and [status](docs/status.md).

## Technical documentation and reports

The README introduces; the engineering evidence lives in the docs:

- **Portfolio:** [79-page report](docs/Full-Report.md) · [complete PDF](https://github.com/Dweaver425/Pi-Core-Distributed-AI-Infrastructure/raw/refs/heads/main/docs/Pi-Core-Portfolio.pdf) (16-page technical report + 62-page engineering specification)
- **Engineering notes:** [infrastructure](docs/infrastructure.md) · [cluster hardware](docs/pi-cluster-hardware.md) · [modular enclosure design](docs/modular-enclosure-design.md) · [photo gallery](docs/photo-gallery.md) · [status](docs/status.md) · [measurements](docs/measurements.md) · [memory admission](docs/memory-admission.md) · [firewall recovery](docs/firewall-recovery.md) · [Windows inference services](docs/windows-inference-services.md) · [attribution](docs/attribution.md)
- **Security and history:** [SECURITY.md](SECURITY.md) · [CHANGELOG.md](CHANGELOG.md) · [CONTRIBUTING.md](CONTRIBUTING.md)
- **Example:** [offline gateway replay](examples/window.json) — no server or network needed ([tests](tests/test_demo.py)).

## My role and assistance

I own design decisions, scope, authorization, and acceptance criteria; Hermes handled implementation and experiments, Codex documentation and evidence checks. The physical build is mine — I adapt the designs, print the parts, and assemble the cluster. [Attribution](docs/attribution.md) · [Security](SECURITY.md) · [Revision history](CHANGELOG.md)
