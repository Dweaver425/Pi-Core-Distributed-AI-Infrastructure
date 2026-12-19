# Independent inference services on the RTX 5090

**Engineering addendum — December 19, 2026.** This supplements the December 13 portfolio, rather than rewriting the historical evidence. The deployment evidence below comes from the operator's PowerShell output and Hermes's engineering reports; it has not been reproduced by this repository's offline CI. Network addresses, credentials, host identifiers, raw logs, production manifests and private deployment scripts are deliberately omitted.

## Design objective

Pi-Core separates coordination from compute and monitoring. I extended that principle to the Windows inference workstation: model execution, authorized external inference access, and lifecycle management should be independently operated. I want the model to be stopped when GPU capacity is needed elsewhere, without taking down the management interface or recreating the public inference access configuration. An available gateway does not mean a loaded model; requests require both.

```mermaid
flowchart LR
    H[Hermes / authorized private client] --> B
    F[Authorized external client] --> T[Tailscale Funnel / HTTPS]
    T --> G[Friend Gateway]
    G --> B[BasaltEngine / RTX 5090]
    D[Homarr / private dashboard] --> C[Model Controller]
    C -. fixed service actions .-> G
    C -. fixed service actions .-> B
    E[Four-node EXO cluster] -. alternate backend under qualification .-> H
```

Solid lines are inference request paths; dotted lines are control or alternate routing. This is a logical design, not a live network map. The management API is intended for authenticated private access only, not the public gateway. The service-mode controller is active; the two widget definitions have imported, but their configured rendering and destructive control actions still need live acceptance.

| Component | Function | Lifecycle |
|---|---|---|
| BasaltEngine | Serves the existing Basalt model on the RTX 5090 | Manual Windows service; no model autoload at boot |
| Friend Gateway | Authenticated, rate-limited inference-only reverse proxy | Separate automatically started service; can run while the engine is offline |
| Model Controller | Fixed-name lifecycle actions, model/GPU preflight and status | Separate Windows service; updated service-control API active and authenticated |
| Homarr | Private dashboard with launcher/status widgets | Existing dashboard on Dell Linux; two new definitions imported; credential and runtime acceptance pending |
| Hermes | Agent using local inference or a qualified alternate endpoint | Client, not a prerequisite for the engine service |
| EXO | Four Apple M4 Pro nodes over Thunderbolt 5 | Separate inference backend; tool-loop reliability still under qualification |

## Why a separate service matters

The original controller could spawn Basalt as a descendant. Restarting or crashing the supervisor could terminate the model and interrupt inference, even if the model process used the Windows breakaway creation flag. An isolated NSSM tree-survival test returned TERMINATED for both plain and breakaway children on planned restart and parent-crash recovery. A separate dummy engine service survived a simulated controller crash and reconnected without a duplicate start (operator-reported CRASH_SAFE).

The replacement uses a dedicated Windows service, with lifecycle management through the Service Control Manager rather than spawning inference under the controller. The controller is intended to refuse duplicate starts, preserve GPU headroom and Strata exclusivity checks, and refuse unauthorized or external process termination. The real engine was started separately and Hermes reports that neither of its two Basalt processes descends from the controller. The operator then restarted the controller twice in production. In both cases, the two Basalt process IDs and original creation times were unchanged and the model remained loaded with the configured context. This demonstrates survival of the observed control-service restarts, not all possible OS or engine failures.

## Security and runtime design

I originally considered LocalSystem to preserve access to the profile-installed Python runtime. A follow-up inspection showed that the non-elevated owner could modify binaries, dependencies and parent directories that would execute with SYSTEM privileges. Successful SYSTEM GPU visibility did not justify that exposure.

The final engine service uses a dedicated non-administrator account. The application and Python runtime are relocated to a protected machine-wide directory. The engine version (0.7.3), Python version (3.12.10), venv package imports and existing model settings were preserved in the reported compatibility test. The venv is repointed to the relocated base interpreter, excluding unrelated global packages. Volatile totals and logs are redirected to separate writable state storage. The large model artifact remains in its existing location with restricted read access for the service. The previous engine installation remains available for rollback.

| Boundary | Design and observed evidence |
|---|---|
| Engine executable and dependencies | Service account receives read/execute access; corrected create-new probe returned UnauthorizedAccessException and confirmed no file created |
| Model artifact | Read-only service access; read probe succeeded; real model subsequently loaded |
| Runtime state | Separate writable area; state write probe passed |
| User profile | Service-account listing probe denied; this is a scoped test, not a complete host security audit |
| Account | Dedicated non-admin service token observed; live service configured under that account |
| Gateway | Independent restricted account and separate log storage; key/config separate from runtime writes |
| Secrets | No keys or credentials in public manifests or repository. Temporary provisioning credential must be removed after successful migration and administrative rollback files kept separate from runtime-writable state |
| Management | Separate authentication and private network scope; public routes intended for inference only |

A permission check initially reported a false failure because a PowerShell non-terminating error did not enter the catch block. The replacement used a terminating .NET file-create operation and checked actual file creation. The corrected service-account test passed. Its temporary service still returned a startup exception even though fresh results were produced; that was not treated as proof of long-lived service readiness. Real Basalt startup and inference were tested separately.

The old controller remains a separate privilege-review item; isolation of the engine does not imply every workstation process is least privileged. Review its execution identity, executable/dependency ACLs, narrow SCM permissions and secrets handling before claiming system-wide hardening.

## Migration and troubleshooting record

The existing service was kept in place until the protected runtime passed non-disruptive compatibility checks. The agent could not safely perform its own backend cutover: it was reasoning on the very model being stopped. EXO was considered as temporary inference, but a tool-loop reliability issue led to a manual cutover with recovery instructions prepared in advance.

| Issue | Resolution / lesson |
|---|---|
| Service logon failure | Diagnose service credentials and event logs before changing identity. A Windows Hello PIN is not a service password. |
| Gateway service access denied | A separate account could not execute user-profile binaries; a protected, portable runtime resolved the dependency path problem. |
| Machine-wide installer failure | Avoided repeating the MSI installation by using an isolated embeddable Python runtime for the gateway. |
| UTF-8 BOM in a test config | A test config could not parse and previously fell back to production defaults. Adopt BOM-free writes, fail-closed startup and exclusive bind tests. |
| Supervisor killed engine descendants | Measured both planned and crash paths; selected independent service rather than assuming breakaway worked. |
| Missing argument quotes | Verified application, working directory and arguments directly from NSSM parameters; explicitly quoted space-containing paths. |
| False runtime-path gate | SCM reports the service wrapper rather than its managed application. Corrected verification to inspect the actual NSSM parameters. |
| Runtime write-protection false failure | Replaced non-terminating cmdlet probe with physical create-new/denial evidence under the service token. |
| False active-inference status | The controller read only 4 KiB of a 23,297-byte metrics response. An 8 MiB bounded read restored complete parsing; invalid metrics remain fail-safe active. |
| False public-HTTPS status | The first text proxy match selected a private listener. Structured Serve status now associates the enabled Funnel listener with its actual proxy target; production API reports the correct target. |
| Widget import rejected | Both descriptions exceeded the observed 512-character schema limit. Shortened to 172 and 142 characters, keeping functionality unchanged and the gateway generator synchronized. Both definitions subsequently imported. |
| Ambiguous ownership display | The existing managed boolean cannot distinguish service-owned from external processes. Replaced misleading banner with conditional wording; controller still enforces ownership at action time. A future explicit ownership field would enable accurate pre-click display. |

### Safe change procedure

1. Verify an alternative control path, capture a rollback baseline and check active clients.
2. Prepare and validate the replacement runtime and account without touching the loaded model. Test actual service identity, code write denial, model read and state writes. GPU visibility is not real compute.
3. In an agreed idle window, quiesce clients and verify no active or queued inference. Stop only the original owned engine, confirm listener and GPU release, then start the independent service.
4. Require readiness, expected model/context, correct ownership and actual inference before moving to gateway or controller changes. Preserve the prior configuration and artifact.
5. Activate gateway hardening while idle; separately test local and public health, authorized inference, unauthorized rejection and route restrictions.
6. Activate controller service mode only after proving engine ownership is independent. Compare engine process identities and creation times across the controller restart.
7. Import credential-free widget definitions and configure the private secret server-side. Validate rendering and guarded actions; exercise destructive controls only in an agreed idle window.

Never rerun completed installers blindly, start a second model before GPU/port release, or force-kill an unverified process. If activation fails, pause, inspect logs, stop only the failed replacement, confirm release and restore the known-good launch path. The private runbook retains actual commands and paths.

## Gateway hardening and acceptance boundary

The existing gateway already served an authorized external client through HTTPS. The next version uses explicit inference-route allowlisting, separate key/rate-limit enforcement, fail-closed configuration handling and exclusive listener binding. The private controller token must never be shared with inference clients.

The new drain protocol is designed to block admission of new requests before waiting for in-flight inference to finish. Under one admission lock, an accepted request is counted or rejected; stop/restart waits for a confirmed zero count with bounded timeout. On failure or timeout, acceptance is restored. New requests during drain are intended to receive HTTP 503 and Retry-After. Direct/private engine clients also need their own quiescence; gateway drain does not automatically protect every route to the engine. Local probe success, public HTTPS reachability and an authenticated inference are separate checks. Test actual external reachability from an authorized external client, not just the serving host.

The hardened gateway and service-mode controller are active. The operator observed HTTP 401 on an unauthenticated local request and a loaded engine after gateway restart. Hermes reported HTTP 401 for missing/invalid keys, HTTP 403 for denied routes, HTTP 200 for authorized local and public model listing and chat completion, and an SSE streaming response with 28 chunks and a final DONE marker. The public HTTPS tests originated on the serving host; independent external-client confirmation after migration remains open. Rate limits were preserved and reviewed, but not load-tested against production quotas. The live drain flag was not triggered against running inference.

After the first controller restart, Hermes reported authenticated status endpoints and idempotent start, with unsafe arbitrary service paths rejected. Two status bugs were corrected (metrics truncation and selection of the wrong listener); after the second restart, the live API reported idle and public HTTPS available with the correct proxy target.

Both updated widget definitions were imported in Homarr; the operator screenshot showed credential-missing badges on the new widgets. Credential configuration, placement, rendering and guarded action tests were not yet observed. There is no claim of a completed live drain or dashboard lifecycle exercise.

## Directly observed local inference

The operator's terminal showed the newly started BasaltEngine service running, initially reporting loading, then reporting loaded with the configured maximum context of 1,048,576 tokens. A local non-streaming chat completion returned the correct answer to a simple arithmetic question (144), with finish reason stop.

| Measurement | Value |
|---|---:|
| Model | basalt-qwen4 (Qwen4 35B A3B NVFP4) |
| Reported maximum context | 1,048,576 tokens |
| Prompt tokens | 32 |
| Completion tokens | 82 |
| Reasoning tokens (within completion) | 24 |
| Prompt processing | 75.5 ms / 423.8 tokens/s |
| Decode | 222.0 ms / 369.4 tokens/s |
| Draft tokens accepted | 16 of 16 |
| GPU memory before service start | 2,896 of 32,607 MiB |
| GPU memory after load | 30,751 MiB (Hermes follow-up report) |

Decode calculation: 82 / 0.222 = 369.37 tokens/s, consistent with the engine's reported rate. Draft acceptance was 16 / 16 = 100% on this request only. This is a short smoke test, not a 1M-token context qualification, long-context benchmark, peak-throughput study, or controlled comparison against EXO. No inference-overhead claim is established by one post-migration sample.

## EXO reliability investigation

The four-node EXO cluster remains deployed with earlier throughput measurements in [measurements](measurements.md). During this migration, one Hermes session using the 27B four-bit MLX model repeated an identical read-only shell inquiry many times even after duplicate-result warnings. A model listing response and strong decode performance do not establish task completion reliability.

Existing EXO aliases were reported to use the same model with thinking enabled versus disabled and different endpoint identifiers; the actual routing equivalence has not been established. A controlled comparison should hold the endpoint and model constant, vary thinking, and compare real tool-call round trips, completion accuracy, repeated-call count and time. Add a bounded repeated-call policy where supported. Do not use EXO for unattended critical maintenance until it passes that qualification. No EXO topology change was required for the Windows migration.

## Acceptance record and remaining work

| Item | Status at December 19 cutoff |
|---|---|
| Duplicate service-child survival test | Reported failure of plain and breakaway strategies; independent dummy service passed |
| Protected runtime and restricted account | Provisioned; corrected actual-token compatibility and write probe passed |
| Basalt service startup and real local inference | Passed in operator terminal; configured context and valid completion observed |
| Live engine process independence | Passed for two controller restarts: same engine process IDs and creation times, loaded context unchanged |
| Friend Gateway service and remote access | Hardened service active; operator 401/health check passed. Hermes reported authenticated local/public completion and SSE, invalid-key and route-rejection checks. Independent external-client test and live drain remain pending |
| Controller implementation | Service mode active; reported authenticated API, idempotent start, fixed-target rejection and corrected idle/public probes passed. Actual stop/restart actions not yet exercised |
| Widget definitions | Both imported after description correction; new four-request definitions visible. Credential setup, rendering and action testing pending |
| Sustained GPU performance and full 1M input | Not qualified by smoke test |
| EXO agent reliability | Investigation open |

Hermes reported isolated suites of 58 controller, 22 engine service-mode, 20 detachment, 46 gateway coordination, 13 startup and 7 drain checks passing, and 21 additional metrics/Funnel regression checks and combined widget structural checks passing. These are separately reported private suites/checks; no aggregate pass count is asserted because coverage may overlap. They are not runnable from this public repository. The existing offline gateway replay and its eight tests remain a separate synthetic demonstration.

## Next steps

- Configure credentials and verify rendering for both imported Homarr definitions; replace the old launcher only after the new one works. Exercise Stop/Restart in an approved idle window and obtain independent external-client confirmation.
- Test live gateway drain and rate-limit behavior in controlled conditions, including stale flags and client cancellation. Consider an explicit ownership field for accurate widget state without relying on the ambiguous managed boolean.
- Review controller execution privilege and service-writable versus administrative state paths; remove temporary provisioning secrets.
- Run matched inference benchmarks and high-context admission tests; assess EXO/Hermes tool-loop reliability separately.
- Preserve the dated portfolio as historical evidence and use this addendum/status table for newer findings.

[Project status](status.md) · [Measurements](measurements.md) · [Security boundary](../SECURITY.md) · [Project overview](../README.md)
