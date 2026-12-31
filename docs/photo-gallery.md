# Photo gallery — cluster build

**Added December 31, 2026.** Photographs of the current Pi-Core cluster build: the 3D-printed rack enclosure, its ventilation and cabling, and the peripherals that serve it. All images are published as optimized JPEGs with **all metadata stripped, including location data** (see the processing record below).

The full-resolution originals stay with me; the repository carries the optimized versions embedded here and in the [README](../README.md).

## Gallery

### 1. Four-node rack, front view

![Four-node cluster rack, front view](../photos/rack-front.jpg)

The assembled cluster: four node tiers stacked in the printed rack, every tier powered (status LEDs lit on all four), one cable run per tier exiting at the right. The in-line power module at the left carries the "Loop Prevention" label with its On/Off slide switch. White printed frame and cradles against the red honeycomb-ventilated side panels.

### 2. Rack, three-quarter view

![Cluster rack, three-quarter view](../photos/rack-three-quarter.jpg)

Three-quarter view of the same build: the red hexagonal-ventilation side panels, the white printed shelves and board cradles, the per-tier cable pass-throughs on the right, and the Loop Prevention power module feeding the stack from the left. The rear black distribution box gathers the per-tier cable runs.

### 3. Enclosure ventilation and network cabling

![Enclosure with USB and Ethernet cabling](../photos/network-cabling.jpg)

The enclosure's perforated-ventilation construction with the Raspberry Pi branding on the top face, USB runs entering along one side, and white Ethernet runs at the opposite end with link-activity LEDs visible in the connectors. The powered USB hub in the foreground shows per-port activity LEDs.

## Image processing record

Every published image was resized, re-encoded and stripped of metadata before committing:

| Original capture | Published file | Processing |
|---|---|---|
| IMG_0509 | `photos/rack-front.jpg` | 3024 × 4032 → 1500 × 2000; JPEG quality 85, progressive; ≈ 268 KB; EXIF removed (source contained a GPS location record) |
| IMG_0504 | `photos/rack-three-quarter.jpg` | 3024 × 4032 → 1500 × 2000; JPEG quality 85, progressive; ≈ 295 KB; EXIF removed (source contained a GPS location record) |
| IMG_0506 | `photos/network-cabling.jpg` | 3024 × 4032 → 1500 × 2000; JPEG quality 85, progressive; ≈ 270 KB; EXIF removed (source contained a GPS location record) |

Captured December 31, 2026. Orientation corrected at processing time; no other edits.

## Planned additions

- **CAD renders and prototype photographs** from the [modular enclosure design project](modular-enclosure-design.md) as phases complete.
- **Internal layout, switch and power-detail shots** as the hardware documentation is consolidated (see the pending entries in [pi-cluster-hardware.md](pi-cluster-hardware.md)).

## Notes

- Node-board identification and per-component purchase records are being consolidated into the hardware documentation; items not yet verified are marked pending there rather than described from photographs alone.
- These photographs document my own equipment on my own desk. No credentials, screen content or network identifiers are visible in the published images.
