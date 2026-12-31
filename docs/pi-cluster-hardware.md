# Raspberry Pi cluster — hardware and enclosure

**Added December 31, 2026.** This documents the physical Pi-Core cluster: the component inventory, the 3D-printed enclosure, and the bill of materials. Rule I hold myself to here: everything marked *documented* comes from my inventory or the build record; everything *pending* is not yet recorded, and I do not invent specifications, costs or links to fill a gap.

## Cluster hardware

| Component | Specification | Source / status |
|---|---|---|
| Cluster computers | 4 × Raspberry Pi 3 Model B Rev 1.2 | Owner inventory — owner-confirmed December 31, 2026 |
| 3D printer | Snapmaker U1 (four-toolhead FDM toolchanger) | Owner inventory — documented; description corrected per owner, December 31, 2026 |
| Filament | PLA+ — red and white, per the finished prints | Owner inventory — documented |
| Network switch | 5-port Ethernet switch; carries the "Loop Prevention" loop-prevention networking feature (owner-confirmed December 31, 2026 — a networking setting, not power distribution) | Sourced from Micro Center — exact model, link and cost: **pending** |
| Power distribution | Powered USB hub (device type owner-confirmed December 31, 2026) | Sourced from Amazon — exact model, link and cost: **pending** |
| Cabling | Ethernet and power cables, one run per node tier | Documented |
| Enclosure | 3D-printed four-tier rack case (white frame and cradles, red honeycomb-ventilated side panels, red top lid) | Adapted and modified in Autodesk Fusion 360 from existing enclosure designs; printed on the Snapmaker U1 — documented |

## Node specification

Board-level specifications below are the published Raspberry Pi 3 Model B specifications; the build configuration is what I verified on the fleet.

- **Board:** Raspberry Pi 3 Model B Rev 1.2 — quad-core ARM Cortex-A53 @ 1.2 GHz, 1 GB RAM, 100 Mbit Ethernet, 4 × USB 2.0, microSD boot (published Raspberry Pi documentation). The on-board Wi-Fi is present but unused: `wlan0` is disabled on every node and the cluster is wired-only.
- **OS:** Debian 13 (trixie), 64-bit (aarch64).
- **Kernel:** 6.18.65+rpt-rpi-v8 on all four nodes (December 13–14, 2026 maintenance window).
- **Network:** dedicated 5-port Ethernet switch; static DHCP leases keyed to each node's Ethernet address; Tailscale 1.106.5 for the private overlay.
- **Management:** per-node dedicated SSH keys plus a separate recovery key path; Ansible from the Dell server.

## Roles and services

| Hostname | Role | Services |
|---|---|---|
| `pi-core-01` | Coordinator | Agent-bus coordinator/registry, Pi-hole DNS, workstation power reports |
| `pi-core-02` | Gateway candidate A | Telemetry adjacency; exit node offered |
| `pi-core-03` | Gateway candidate B | Networking and recovery |
| `pi-core-04` | Worker | Bounded compute |

`pi-core-02` and `pi-core-03` also carry the shared virtual-address ingress (Keepalived VRRP + HAProxy SSH frontends; measured failover ≈ 6.9 s, failback ≈ 5.0 s). Full service detail: [infrastructure record](infrastructure.md).

## Enclosure build

The current build is an open-front vertical rack printed in two colors:

- **Frame and cradles (white):** printed shelves, board cradles and corner posts; each tier holds one node board on standoffs.
- **Side panels (red):** hexagonal honeycomb ventilation pattern; per-tier cable pass-throughs on the right side, one run per node.
- **Top lid (red):** with raised lettering.

Design software: **Autodesk Fusion 360** — I adapted and modified existing enclosure models rather than claiming full original authorship. Printed on the **Snapmaker U1** (four-toolhead FDM toolchanger) in **PLA+**.

**Print statistics (duration, filament consumption): not recorded — pending.** I will add them from the slicer's print history when the records are consolidated. The [modular enclosure redesign](modular-enclosure-design.md) supersedes this build as a project and carries its own print statistics when prototypes are produced.

## Bill of materials

| Item | Qty | Detail | Status |
|---|---:|---|---|
| Raspberry Pi 3 Model B Rev 1.2 | 4 | 1 GB RAM nodes, wired-only build | Documented |
| microSD cards | 4 | One per node; capacity not recorded | Pending |
| 5-port Ethernet switch | 1 | Micro Center purchase; includes the Loop Prevention networking feature | Model/link/cost pending |
| Powered USB hub | 1 | Amazon purchase — the build's power distribution device | Model/link/cost pending; device type owner-confirmed |
| Ethernet cables | 4+ | One per node tier | Documented |
| Power cables | per build | Node feeds + power-source input | Documented |
| 3D-printed enclosure | 1 set | Adapted Fusion 360 designs, PLA+ (red/white) | Documented; print stats pending |
| Filament (PLA+) | — | Red and white spools | Brand not recorded — pending |

## Verification notes

- This document describes the **existing** physical build. The planned modular rebuild that would integrate the nodes, switch and power distribution into one unit is a separate ongoing project — [modular enclosure design](modular-enclosure-design.md) — and is not part of this record.
- Node count, board model (4 × Raspberry Pi 3 Model B Rev 1.2), the switch's Micro Center origin and its Loop Prevention networking feature, the Amazon power device (a powered USB hub), the adapted Fusion 360 designs and the Snapmaker U1 / PLA+ build are owner-confirmed (December 31, 2026). Total Raspberry Pi inventory: five — four cluster nodes plus one off-site observer — verified against the tailnet December 31, 2026.
- Node OS, kernel, services and the virtual ingress were verified live on December 13–15, 2026 (commissioning report, maintenance log and overnight verification on the operator hosts).
- Build photographs: [photo gallery](photo-gallery.md). Per-component purchase records (exact switch and hub models, links, costs) and print statistics remain pending and stay marked pending above rather than being estimated.
