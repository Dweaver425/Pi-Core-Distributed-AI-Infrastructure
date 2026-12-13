# Reading the measurement record

The recorded EXO reference used Qwen3.8-27B-MLX-4bit, streamed output and a budget of 128 tokens. Decode is in tokens per second. First-delta times include prefill and may precede visible answer text.

| Series | Completed | Peak overlap | Median first delta, seconds | Median decode |
|---|---:|---:|---:|---:|
| Serial reference | 15/15 | 1 | 0.6818 | 45.032 |
| Cold code | 1/1 | 1 | 601.6781 | 28.702 |
| Warm code | 1/1 | 1 | 1.6588 | 27.613 |
| Code and reasoning mix | 12/12 | 4 | 114.3178 | 20.4335 |
| Quiet cooldown | 9/9 | 1 | 0.7602 | 42.838 |
| Margin probe | 1/1 | 1 | 663.1368 | 27.561 |

The harness reports a 102.4783-second lower-middle p50 for concurrent traffic. The table averages sorted positions six and seven. Counting overlapping monotonic intervals independently confirmed peak concurrency four. Fixture names were unreliable indicators of token count, so the analysis uses server usage.

The 0.90 pressure threshold was rejected in favor of 0.70. Increasing the cache allowance from 2.4 to 4.8 GB did not establish a repeatable advantage over control. The separate C8 admission trial produced three completions and nine errors classified as deferrals by the workstream. Experimental watchdog aborts at 96K and 128K show why the single clean success cannot set a mixed-use limit.

Evidence comes from the December 13 benchmark report, results and decisions logs, prefill investigation, C8 window record and request series. Raw records and experimental patches are excluded for privacy and attribution review.
