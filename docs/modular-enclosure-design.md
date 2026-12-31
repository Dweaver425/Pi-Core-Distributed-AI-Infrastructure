# Modular cluster enclosure — design project

**Status: ongoing engineering project. Nothing in this document is a completed design.** Added December 31, 2026.

## Objective

Transform the current four-node rack build into a **compact, organized, portable, self-contained unit**: the entire Pi-Core cluster — computers, switch, power distribution — in one enclosure that stays accessible and modular.

The current build (documented in [pi-cluster-hardware.md](pi-cluster-hardware.md)) separates the node rack from the switch and power distribution, with per-tier cabling running outside the printed structure. The redesign folds everything into one unit without sacrificing the properties that make the current build work: every node reachable, every cable traceable, ventilation unobstructed.

## Planned features

From my design brief:

1. All four Raspberry Pi boards in one unit.
2. The 5-port Ethernet switch integrated.
3. The power distribution hardware (today's powered USB hub) integrated.
4. Integrated Ethernet and power cable management.
5. Ventilation and cooling provisions.
6. Accessible networking and power connections.
7. Removable and replaceable modular components.
8. Easy maintenance and disassembly.
9. Expansion capability for future hardware.

## Design constraints and open questions

These are the questions the design has to answer; none is settled yet.

| Area | Question | How I will answer it |
|---|---|---|
| Thermal | Do four Pi 3B nodes plus the switch stay within safe temperatures in a sealed unit? | Measured node temperatures under load; airflow path through the honeycomb panels; iterate vent area |
| Power | What is the measured draw of the full stack, and what power source carries it — today's mains-fed powered hub, or a future battery? | Bench measurement per node and aggregate; hub capacity documentation (pending in the hardware record) |
| Modularity | What separates cleanly into sub-assemblies — node trays, switch bay, power bay, cable channels? | Concept layout in Fusion 360; one sub-assembly per printed part group |
| Serviceability | Can a node be swapped without disassembling the unit? Are connectors and labels reachable with the unit assembled? | Maintenance-access review per bay; tool-free access as a target, verified in prototype |
| Expansion | Is there headroom for a fifth node or future hardware without a redesign? | Bay pitch and internal volume budgeted against a planned expansion slot |
| Print | Do all parts fit the Snapmaker U1 build volume, and how does the unit segment for printing? | Segmentation plan per part; print statistics recorded per prototype |

## Development roadmap

| Phase | Deliverable | Status |
|---|---|---|
| 0. Current build documented | Hardware record, bill of materials, photographs | **Complete** (December 31, 2026) |
| 1. Requirements frozen, concept layout | Feature list confirmed against constraints; block-layout concept in Fusion 360 | Planned |
| 2. Modular sub-assemblies | Printed designs for node trays, switch bay, power bay, cable channels | Planned |
| 3. Prototype v1 | First print; fit check against real hardware | Planned |
| 4. Integration testing | Thermal, cabling, maintenance-access and power-budget testing; issue log | Planned |
| 5. Revision v2 and release | Design revisions from test results; final CAD release; print statistics recorded | Planned |

## Future CAD models and prototypes

This section is a placeholder that grows as the project progresses. Entries are added only when they exist.

### CAD renders

*To be added — concept and detail renders from Fusion 360.*

### Prototype photographs

*To be added — photographs of each printed prototype and of the integrated unit.*

### Design revision log

| Date | Revision | Change | Evidence |
|---|---|---|---|
| — | — | *No revisions recorded yet* | — |

## Relationship to the rest of the project

The cluster itself stays in production throughout: this is a rebuild of the physical integration, not a change to the services. When a prototype phase requires moving live nodes, the migration and rollback steps get recorded here before the nodes move.
