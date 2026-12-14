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
| Is validation independent? | The evaluation inputs are held out from fitting. The experiment record freezes the estimate during this evaluation. | Compare predictions with measured peaks before tuning or accepting the estimate. |

The second window is still open. Before accepting this design for production, I need to review the held-out measurements, brief peaks, warmup refusals, cancellations, agreement across machines and concurrent workloads.

My sources are the first-window verdict, second-phase design, experimental work log, qualification matrix and defect register.

## My development priorities

[See the nine next steps, from restoring service to testing a context of 156,000 tokens.](../README.md#my-development-priorities)
