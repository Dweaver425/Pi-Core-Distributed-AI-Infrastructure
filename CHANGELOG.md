# Revision history

## December 31, 2026 · README redesign and accuracy corrections

Rewrote the README as a personal portfolio introduction — shorter, organized into nine sections, cluster photographs near the top, and the engineering evidence behind organized documentation links (the 79-page portfolio, technical reports, measurement records, security documentation and incident reports are unchanged). Applied owner-confirmed and live-verified accuracy corrections: the Dell server is a Latitude 7420 (verified via DMI; the earlier OptiPlex record was stale), total Raspberry Pi inventory is five (tailnet-verified), the Snapmaker U1 is described as a four-toolhead FDM toolchanger, the Amazon-sourced power device is a powered USB hub (owner-confirmed), Thunderbolt 5 bandwidth is presented as theoretical with measured inference throughput stated separately, and enclosure attribution is generic (adapted and modified existing models in Fusion 360). Added the sandbox dashboards (3D-printing business, infrastructure power telemetry, active A2A collaboration) as in-development items.

## December 31, 2026 · hardware documentation corrections

Owner-confirmed the cluster hardware record: four Raspberry Pi 3 Model B Rev 1.2 nodes, and the "Loop Prevention" marking as the Ethernet switch's loop-prevention networking feature — not a power-distribution component. Corrected the hardware table, bill of materials, photo captions and architecture diagram accordingly. The hardware record now states explicitly that it describes the existing build, while the modular enclosure redesign remains a separate planned project. Purchase records and print statistics remain pending.

## December 31, 2026 · infrastructure and hardware documentation

Added the current verified infrastructure record: the four-node Pi-Core cluster (hostnames, roles, services, shared ingress, maintenance state), the off-site observation node, the four-node EXO Mac cluster with the December 20 stabilization results and dated benchmarks, the RTX 5090 workstation with the BasaltEngine production service and the Strata relationship, the Hermes A2A network, the Dell Linux server, dashboards, telemetry and power reporting, and the networking architecture. Added physical-build documentation: cluster hardware and bill of materials, the 3D-printed enclosure, and the planned modular enclosure redesign with its roadmap. Added a photo gallery (optimized, metadata-stripped photographs) and a cluster/network architecture diagram. Addresses, credentials and network identifiers remain omitted; the December 13 portfolio, the December 19 addendum and the offline experiment are unchanged.

## December 19, 2026 · engineering addendum

Documented the independent Basalt engine service, protected runtime, restricted service account, inference gateway controls, migration troubleshooting and measured local completion. Recorded two production controller restarts with unchanged Basalt PIDs and creation times, authenticated public inference/streaming checks from the serving host, live fixes for metrics and Funnel status, and successful Homarr imports after manifest corrections. Distinguished implemented and isolated-tested features from live acceptance still pending. Recorded the EXO tool-call reliability issue and preserved the December 13 portfolio and offline experiment unchanged.

## 2.1 · December 13, 2026

I documented the completed maintenance, separated the firewall incident from the coordinator reboot and updated the architecture and verification evidence. I added my implementation status, experimental progress and supplemental engineering specification. My nine development priorities start with verified restoration and end with qualification at 156 thousand tokens.

## 2.0 · December 13, 2026

Removed a capture pointer from Grafana, concealed the monitoring group number and corrected three screenshot boundaries. The report embeds the original resolution of each published image.

Expanded technical terms, units and diagram labels throughout the report and project guides. The offline example now names both gateways in full.

Reconciled commissioning, gateway and monitoring records. Compared baseline and experimental inference outcomes. Added redacted interface evidence, an isolated fixed-target replay, regression tests and the technical report.

## 1.0 · December 12, 2026

Private engineering baseline with a December 11 evidence cutoff. Original sources and course references remain outside this repository.
