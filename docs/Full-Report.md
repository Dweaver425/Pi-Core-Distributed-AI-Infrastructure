# Pi-Core | Full report

**Dylan Weaver** · [Download all 79 pages for search and printing](https://github.com/Dweaver425/Pi-Core-Distributed-AI-Infrastructure/raw/refs/heads/main/docs/Pi-Core-Portfolio.pdf) · [Project overview](../README.md)

I start with the systems I built and the results I measured. The engineering specification follows on page 18. Page numbers below follow the combined volume. Each section keeps its original printed numbering.

## Contents

- [Project guide](#page-1)
- [Illustrated technical report](#page-2) · [Development priorities](#page-17)
- [Engineering specification and design](#page-18) · [Requirements](#page-25) · [Use cases](#page-39)
- [Memory admission](#page-70) · [Verification](#page-75) · [Subject index](#page-79)

### Page 1

![Page 1 of 79 — Pi-Core project guide](report-pages/page-01.png)

[Back to contents](#contents)

### Page 2

![Page 2 of 79 — Illustrated technical report](report-pages/page-02.png)

### Page 3

![Page 3 of 79 — System boundaries](report-pages/page-03.png)

### Page 4

![Page 4 of 79 — A reachable address can refuse service](report-pages/page-04.png)

### Page 5

![Page 5 of 79 — An hourly write conflict](report-pages/page-05.png)

### Page 6

![Page 6 of 79 — Gateway health and alert scope](report-pages/page-06.png)

### Page 7

![Page 7 of 79 — Telemetry and management boundaries](report-pages/page-07.png)

### Page 8

![Page 8 of 79 — Seeing a task without dispatching it](report-pages/page-08.png)

### Page 9

![Page 9 of 79 — What the four ranks can sustain](report-pages/page-09.png)

[Back to contents](#contents)

### Page 10

![Page 10 of 79 — Cold prefill dominates response time](report-pages/page-10.png)

### Page 11

![Page 11 of 79 — Admission before prefill](report-pages/page-11.png)

### Page 12

![Page 12 of 79 — Verification and engineering decisions](report-pages/page-12.png)

### Page 13

![Page 13 of 79 — What changed during maintenance](report-pages/page-13.png)

### Page 14

![Page 14 of 79 — A healthy local service with no remote access](report-pages/page-14.png)

### Page 15

![Page 15 of 79 — What I verified after the repair](report-pages/page-15.png)

### Page 16

![Page 16 of 79 — How I test memory admission](report-pages/page-16.png)

### Page 17

![Page 17 of 79 — My development priorities](report-pages/page-17.png)

[Back to contents](#contents)

### Page 18

![Page 18 of 79 — Engineering specification and design](report-pages/page-18.png)

### Page 19

![Page 19 of 79 — Table of contents](report-pages/page-19.png)

[Back to contents](#contents)

### Page 20

![Page 20 of 79 — Table of contents, continued](report-pages/page-20.png)

### Page 21

![Page 21 of 79 — List of figures](report-pages/page-21.png)

### Page 22

![Page 22 of 79 — Figures and tables](report-pages/page-22.png)

### Page 23

![Page 23 of 79 — System boundaries](report-pages/page-23.png)

### Page 24

![Page 24 of 79 — Revision history and evidence policy](report-pages/page-24.png)

### Page 25

![Page 25 of 79 — Requirements register / 1](report-pages/page-25.png)

### Page 26

![Page 26 of 79 — Requirements register / 2](report-pages/page-26.png)

### Page 27

![Page 27 of 79 — Requirements register / 3](report-pages/page-27.png)

### Page 28

![Page 28 of 79 — Requirements register / 4](report-pages/page-28.png)

### Page 29

![Page 29 of 79 — Requirements register / 5](report-pages/page-29.png)

[Back to contents](#contents)

### Page 30

![Page 30 of 79 — Requirements register / 6](report-pages/page-30.png)

### Page 31

![Page 31 of 79 — Agent and inference actors](report-pages/page-31.png)

### Page 32

![Page 32 of 79 — Operations and recovery actors](report-pages/page-32.png)

### Page 33

![Page 33 of 79 — Measurement and review actors](report-pages/page-33.png)

### Page 34

![Page 34 of 79 — Commissioning four independent hosts](report-pages/page-34.png)

### Page 35

![Page 35 of 79 — Observer classes and ownership](report-pages/page-35.png)

### Page 36

![Page 36 of 79 — Measurement and advisory policy](report-pages/page-36.png)

### Page 37

![Page 37 of 79 — Data identities and state transitions](report-pages/page-37.png)

### Page 38

![Page 38 of 79 — How to read the operation model](report-pages/page-38.png)

### Page 39

![Page 39 of 79 — Use case 1 Delegate a task](report-pages/page-39.png)

[Back to contents](#contents)

### Page 40

![Page 40 of 79 — Use case 2 Resume a conversation](report-pages/page-40.png)

### Page 41

![Page 41 of 79 — Use case 3 Wait for a slow peer](report-pages/page-41.png)

### Page 42

![Page 42 of 79 — Use case 4 Deny out-of-scope access](report-pages/page-42.png)

### Page 43

![Page 43 of 79 — Use case 5 Reconcile delivery](report-pages/page-43.png)

### Page 44

![Page 44 of 79 — Use case 6 Stream inference](report-pages/page-44.png)

### Page 45

![Page 45 of 79 — Use case 7 Bound long prefill](report-pages/page-45.png)

### Page 46

![Page 46 of 79 — Use case 8 Record token usage](report-pages/page-46.png)

### Page 47

![Page 47 of 79 — Use case 9 Replay buffered events](report-pages/page-47.png)

### Page 48

![Page 48 of 79 — Use case 10 Reach a fixed node](report-pages/page-48.png)

### Page 49

![Page 49 of 79 — Use case 11 Transfer gateway ownership](report-pages/page-49.png)

[Back to contents](#contents)

### Page 50

![Page 50 of 79 — Use case 12 Handle quorum loss](report-pages/page-50.png)

### Page 51

![Page 51 of 79 — Use case 13 Detect an outage](report-pages/page-51.png)

### Page 52

![Page 52 of 79 — Use case 14 Submit a bounded job](report-pages/page-52.png)

### Page 53

![Page 53 of 79 — Use case 15 Restore a backup](report-pages/page-53.png)

### Page 54

![Page 54 of 79 — Use case 16 Commission a node](report-pages/page-54.png)

### Page 55

![Page 55 of 79 — Use case 17 Qualify context](report-pages/page-55.png)

### Page 56

![Page 56 of 79 — Use case 18 Collect power](report-pages/page-56.png)

### Page 57

![Page 57 of 79 — Use case 19 Recover meter data](report-pages/page-57.png)

### Page 58

![Page 58 of 79 — Use case 20 Compare energy per token](report-pages/page-58.png)

### Page 59

![Page 59 of 79 — Use case 21 Audit a trace](report-pages/page-59.png)

[Back to contents](#contents)

### Page 60

![Page 60 of 79 — Use case 22 Rank eligible endpoints](report-pages/page-60.png)

### Page 61

![Page 61 of 79 — Use case 23 Reproduce the evidence](report-pages/page-61.png)

### Page 62

![Page 62 of 79 — From delegation to an observable result](report-pages/page-62.png)

### Page 63

![Page 63 of 79 — Seeing a task without dispatching it](report-pages/page-63.png)

### Page 64

![Page 64 of 79 — A reachable address can refuse service](report-pages/page-64.png)

### Page 65

![Page 65 of 79 — An hourly write conflict](report-pages/page-65.png)

### Page 66

![Page 66 of 79 — Gateway health and alert scope](report-pages/page-66.png)

### Page 67

![Page 67 of 79 — Telemetry and management boundaries](report-pages/page-67.png)

### Page 68

![Page 68 of 79 — What the four ranks can sustain](report-pages/page-68.png)

### Page 69

![Page 69 of 79 — Cold prefill dominates response time](report-pages/page-69.png)

[Back to contents](#contents)

### Page 70

![Page 70 of 79 — Admission before prefill](report-pages/page-70.png)

### Page 71

![Page 71 of 79 — Verification and engineering decisions](report-pages/page-71.png)

### Page 72

![Page 72 of 79 — What changed during maintenance](report-pages/page-72.png)

### Page 73

![Page 73 of 79 — A healthy local service with no remote access](report-pages/page-73.png)

### Page 74

![Page 74 of 79 — What I verified after the repair](report-pages/page-74.png)

### Page 75

![Page 75 of 79 — How I test memory admission](report-pages/page-75.png)

### Page 76

![Page 76 of 79 — My development priorities](report-pages/page-76.png)

### Page 77

![Page 77 of 79 — References and glossary](report-pages/page-77.png)

### Page 78

![Page 78 of 79 — Traceability and reproduction](report-pages/page-78.png)

### Page 79

![Page 79 of 79 — Subject index](report-pages/page-79.png)

[Back to contents](#contents) · [Project overview](../README.md)
