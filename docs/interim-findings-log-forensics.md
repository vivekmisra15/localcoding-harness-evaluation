# Local Coding Harness Evaluation — Interim Findings and Log Forensics

**Status:** Interim findings
**Date:** 22 December 2026
**Scope:** Goose and Codex forensics; next-step experimental plan

Historical note: This document captures the forensic findings and experimental plan as of 22 December 2026. The subsequent Aider Task 01 experiment was completed on 23 December 2026; its results are documented separately.

## 1. Purpose

The purpose of this investigation is to understand why local coding agents did not successfully complete straightforward repository tasks using Qwen2.5-Coder 7B through Ollama.

The investigation is deliberately limited. We are not reopening the broader harness evaluation or adding more coding agents.

The current focus is:

1. Inspect existing logs and understand observed failures.
2. Test Aider with the existing local model.
3. Consider one additional model if the evidence justifies it.

The benchmark workspaces and original run logs are to remain unchanged.

## 2. Environment

| Component | Configuration |
|---|---|
| Hardware | MacBook Pro M2 Pro, 16 GB unified memory |
| Local model runtime | Ollama 0.40.25 |
| Primary model | Qwen2.5-Coder 7B |
| Python | 3.12.16 |
| Package manager | UV |
| Project | `localcoding-harness-evaluation` |

The benchmark was designed to evaluate the complete coding experience: model, harness, tool execution, workspace permissions and task completion.

## 3. Goose findings

Two Goose sessions were examined.

| Task | Session | Duration | Result |
|---|---|---:|---|
| Task 01 — Simple repository task | `20261220_5` | 3m42s | No successful implementation or test execution recorded |
| Task 02 — Multi-file feature | `20261220_4` | 6m16s | No successful implementation or test execution recorded |

### Configuration findings

- Provider: Ollama.
- Model: `qwen2.5-coder:7b`.
- Goose mode: `approve`.
- `toolshim`: `false`.
- The built-in `developer` extension was enabled. Its description includes writing and editing files and executing shell commands.

### Log findings

The session database was inspected, including message content and message element types.

The recorded message elements were text. No structured tool-call or tool-result content was found in the examined sessions.

The assistant responses included implementation plans or code presented as text, rather than recorded execution of filesystem or shell tools.

### Interpretation

The evidence does not support the explanation that Goose lacked its developer tools.

A possible explanation is that the model did not produce tool calls in the format expected by the harness. The `toolshim: false` setting is also worth noting, but there is no evidence that it caused the failure.

**Conclusion:** Goose did not successfully execute the tasks in the recorded sessions. The precise reason remains unconfirmed.

## 4. Codex findings

Three separate matters need to be distinguished.

### 4.1 Connection test — 20 December

Session:
`01a293ee-1d28-7123-bf06-e3dda105f0ef`

- Codex CLI: 0.179.0.
- Provider: Ollama.
- Model: `qwen2.5-coder:7b`.
- Working directory: project root.
- Duration: approximately 22.7 seconds.
- Time to first token: approximately 22.4 seconds.

The prompt explicitly instructed Codex to return a fixed sentence and not use tools.

The model returned the expected sentence.

This was a connection test, not a benchmark. Its read-only filesystem configuration is not evidence about the permissions used in the subsequent Task 01 benchmark.

### 4.2 Task 01 — Simple repository task

Session:
`01a29696-5eb9-7f73-87ae-beea24dbf669`

- Codex CLI: 0.179.0.
- Provider: Ollama.
- Model: `qwen2.5-coder:7b`.
- Working directory: the correct Task 01 Codex fixture.
- Approval policy: `on-request`.
- Filesystem permission: `workspace-write`.
- Network access: restricted.
- Duration: approximately 27.3 seconds.
- Time to first token: approximately 24.9 seconds.

The task prompt explicitly required Codex to create:
- `word_count.py`
- `test_word_count.py`

It also required running the tests and reporting the results. There was no instruction prohibiting tool use.

The filesystem permission profile confirms write access to the correct Task 01 workspace.

### 4.3 What happened in the Codex response

The model returned the following as ordinary assistant text:

`multi_agent_v1.spawn_agent`

It included JSON-like arguments describing a request to create the Python module and test file.

However, the session records contain:
- No `function_call` record.
- No `function_call_output` record.
- No recorded child-agent execution.
- No recorded shell command or test execution.

The workspace did not contain the requested implementation files.

This is significant: the model produced something resembling a tool invocation, but it was not recorded as an executable tool call.

### Interpretation

Lack of filesystem write permission is not a credible explanation for the Task 01 failure.

The evidence is consistent with a mismatch between the model's output and the tool-call protocol expected by Codex. However, the underlying cause has not been established.

We should not conclude that the model is incapable of coding. The observed failure concerns execution through the harness, not simply code-generation ability.


## 5. Codex Task 02 — Result provenance

The existing `docs/findings.md` records a Codex Task 02 result of 2/10 tests passed, with the requested feature not implemented.

However, the subsequent forensic investigation could not identify a corresponding Codex Task 02 session.

The following checks were performed:

- Searched the available Codex session logs for the literal text `Task 02`; no matching session was found.
- Inspected the Task 02 Codex fixture directory. It contained the original Space Mission Analytics starter project files, with no obvious implementation artefacts.
- Checked the other terminal environment. It used the same `/Users/vivek` home directory and had no custom `CODEX_HOME` configured.
- Rechecked `~/.codex/sessions`. The available session files correspond to the 20 December connectivity test and the 21 December Task 01 run. No third session file was present.

**Assessment:**

The 2/10 evaluator result is retained as part of the historical benchmark record in `findings.md`. However, its underlying Codex session and execution evidence could not be verified.

We should therefore distinguish the recorded evaluator result from a fully evidenced benchmark run. It should not be presented as a confirmed Codex Task 02 session failure.

This is a provenance limitation, not evidence that the recorded evaluator result is incorrect.

## 6. Cross-harness observations

The Goose and Codex Task 01 sessions show a similar pattern:

- The model received a task requiring filesystem and shell operations.
- The harness had the relevant tools available or the workspace had write permission.
- The recorded response did not result in executable tool activity.
- The requested implementation and test execution did not take place.

This raises a credible question about local model and harness tool-call compatibility.

It does not yet establish whether the main issue is:
- Model tool-call generation.
- Tool-call formatting or protocol compatibility.
- Harness-specific integration with Ollama.
- A configuration issue not yet identified.

Further experimentation should be designed to distinguish these possibilities, rather than adding more harnesses.

## 7. Updated experimental plan

The original broad harness evaluation has been narrowed.

### Experiment 1 — Aider with Qwen2.5-Coder 7B

**Recommendation: Proceed.**

Use the same model and Ollama runtime, but change the harness to Aider.

Start with Task 01 only.

Keep the task prompt and evaluation criteria unchanged. Use a separate Aider workspace so that the existing benchmark workspaces remain untouched.

Record:
- Whether files are created.
- Whether the model invokes tools successfully.
- Whether tests are executed.
- Whether the implementation passes evaluation.
- Elapsed time, retries and human interventions.

If Task 01 succeeds, consider Task 02. If it fails, stop and inspect the logs before doing anything else.

**Purpose:** Determine whether a different harness can successfully use the existing local model for repository-level coding.

### Experiment 2 — One additional model through Codex

**Recommendation: Conditional.**

If Aider also fails to execute tools, test one alternative model through Codex.

Qwen3 8B is the candidate discussed for this experiment.

Use Task 01 only, with a separate workspace and the same basic evaluation criteria.

The purpose is to determine whether changing the model changes Codex's ability to execute tool calls.

If the alternative model succeeds, that would suggest the issue may be specific to the interaction between Qwen2.5-Coder 7B and Codex.

If it also fails, the result would strengthen the case for investigating Codex/Ollama integration or configuration.

This is a diagnostic comparison, not a new model benchmark.

### Explicitly descoped

Do not reopen the following work:

- DeepSeek Harness.
- mini-swe-agent.
- Task 03 debugging benchmark.
- Further harness discovery or comparisons.
- Broad local model benchmarking.

## 8. Experimental controls

For the remaining experiments:

1. Preserve all original run logs and workspaces.
2. Use separate workspaces for new tests.
3. Do not manually correct implementations during a run.
4. Do not rerun a failed task merely to obtain a better result.
5. Record actual tool calls and test execution, not just the final assistant response.
6. Stop if Task 01 fails and the failure requires substantial troubleshooting.
7. Only progress to Task 02 after Task 01 succeeds.

## 9. Current conclusions

| Question | Current assessment |
|---|---|
| Did Goose have developer tools enabled? | Yes |
| Did Goose execute the requested operations? | No execution recorded in the examined sessions |
| Did Codex Task 01 have workspace write access? | Yes |
| Did Codex Task 01 issue an executable tool call? | No executable call recorded |
| Did Codex Task 01 run tests? | No test execution recorded |
| Was Codex Task 02 run? | No confirmed session found |
| Is the model incapable of coding? | Not established |
| Is tool-call compatibility a possible issue? | Yes; credible but unconfirmed |

## 10. Overall assessment

The investigation has moved beyond the initial assumption that the local model may simply be too small or too slow.

The more interesting finding is that the model can return plausible coding instructions and tool-call-shaped output, yet the harness does not execute those instructions.

The next experiments should be small and diagnostic:

- Keep the model constant and change the harness with Aider.
- If needed, keep Codex constant and change the model once.

The objective is to understand where the execution chain breaks, not to conduct another broad evaluation of coding agents.
