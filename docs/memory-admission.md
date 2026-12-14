# How I evaluate memory admission in EXO

**Experimental work in progress.** I keep these trials isolated from my [production reference](measurements.md). My goal is to refuse or defer a request before its initial processing exhausts memory on any participating machine.

## First test window

Each rank contributes its local verdict. The most restrictive result governs all ranks. An accepted request reserves memory until completion, cancellation or failure. The first fixed allowance underestimated activation demand for long inputs. Watchdogs stopped the cold trials labeled 96 thousand and 128 thousand tokens.

For four concurrent submissions, the reference completed all twelve requests. The experimental build completed three and recorded nine deferrals. A flat reservation can overcount shared batch memory. I also saw why a balanced reservation ledger is insufficient. The cancellation trial took about 86 seconds to release memory.

## Second design phase

I used the first window to separate activation estimates by input length. The experimental revision uses a piecewise estimate and treats bounded internal warmup separately. A refused warmup can retain defaults. User requests still go through admission. I keep reservations, observed available memory and watchdog readings separate because released allocations can take time to become available.

## Second test window — preliminary

| Question | Observation so far | Decision |
|---|---|---|
| Can a prefix be reused? | A series with 11,406 input tokens completed three times. Two repeats processed only two new tokens during prefill. | I count this as reuse for that workload. |
| Is the estimate safe? | The cold trial labeled 64 thousand tokens passed admission but triggered the watchdog. | I record an admission safety failure even though the formula was implemented as designed. |
| Does a refusal establish a hardware limit? | Recent memory pressure changed admission outcomes. A cancellation near 83 thousand tokens did not complete. | I separate transient pressure, estimator limits and completed observations. |
| Is validation independent? | The evaluation inputs are held out from fitting. The experiment record freezes the estimate during this evaluation. | I will compare predictions with measured peaks before any tuning or acceptance decision. |

I will close this study only after reviewing the held-out measurements, short-lived peaks, warmup refusal, cancellation, rank agreement and concurrent workloads. The second window is ongoing. I have made no production acceptance claim.

My sources are the first-window verdict, second-phase design, experimental work log, qualification matrix and defect register. [Back to the project](../README.md)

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
