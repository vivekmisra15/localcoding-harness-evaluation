# Local Coding Harness Evaluation

An independent, hands-on investigation into the execution, reliability and usability of AI coding harnesses running local language models.

## 1. Project objective

The central question behind this project is:

**How much of the local coding experience is determined by the model, and how much by the harness through which it operates?**

A local coding model may generate plausible code and explain how to modify a repository. But a useful coding agent must do considerably more:

- Understand the repository and its context.
- Translate instructions into executable actions.
- Read and write files.
- Run shell commands and tests.
- Interpret execution results and recover from errors.
- Report accurately what it has and has not completed.

This investigation looks beyond model-generated answers to examine the complete execution chain: model, harness, tool interface, permissions, workspace and task completion.

The emphasis is on observed behaviour and reproducible evidence, rather than vendor claims or theoretical capability.

## 2. Revised project scope

The project originally set out to compare four coding harnesses across three benchmark tasks.

The initial design covered:

- **Harnesses:** Goose, OpenAI Codex CLI, DeepSeek Harness and mini-swe-agent.
- **Tasks:** A simple repository task, a multi-file coding task and a debugging and recovery task.
- **Model:** Qwen2.5-Coder 7B through Ollama.

The initial experiments highlighted a more fundamental question: in some cases, the model generated plausible implementation instructions or tool-call-shaped output, but the harness did not execute the requested operations.

The investigation was therefore narrowed to understand this model–harness interaction before expanding the benchmark.

### Current focus

- Examine the observed Goose and Codex execution failures.
- Compare Aider using the same Qwen2.5-Coder 7B model and Ollama runtime.
- Establish whether a different harness can successfully execute repository-level coding tasks.
- Consider one alternative model through Codex only if the evidence justifies it.

DeepSeek Harness, mini-swe-agent and the Task 03 debugging benchmark are explicitly descoped. Broad harness discovery and general local-model benchmarking are also outside the current scope.

The original design and rationale are retained in `docs/benchmark-design-decisions.md`.

## 3. Experimental environment

| Component | Configuration |
|---|---|
| Hardware | Apple MacBook Pro M2 Pro |
| Unified memory | 16 GB |
| Model runtime | Ollama 0.40.25 |
| Primary model | Qwen2.5-Coder 7B |
| Model quantisation | Q4_K_M |
| Context window | 32K |
| Python | 3.12.16 |
| Package manager | UV |

The primary diagnostic comparison keeps the model and runtime constant while changing the coding harness.

This helps isolate differences in tool execution and harness behaviour, although it does not eliminate all configuration or integration variables.

## 4. Harnesses examined

| Harness | Role in the investigation | Current status |
|---|---|---|
| Goose | Initial benchmark and session-log investigation | Examined |
| OpenAI Codex CLI | Initial benchmark and session-log investigation | Examined |
| Aider | Diagnostic comparison using the same local model | Task 01 run completed; implementation independently validated
| DeepSeek Harness | Part of original design | Descoped |
| mini-swe-agent | Part of original design | Descoped |

The current investigation is not intended to produce a comprehensive ranking of coding harnesses.

## 5. Benchmark approach

The initial benchmark defined three tasks:

1. **Task 01 — Simple repository task:** Create a Python word-count utility and corresponding unit tests.
2. **Task 02 — Multi-file feature:** Extend an existing Space Mission Analytics application.
3. **Task 03 — Debugging and recovery:** Test the ability to diagnose and repair an existing problem.

Task 01 is the current diagnostic task. Task 02 is conditional on successful Task 01 execution in the relevant experiment. Task 03 is descoped.

The evaluation looks at more than whether the final code appears correct.

Key dimensions include:

- **Task execution:** Were the requested files and changes actually produced?
- **Tool use:** Were filesystem and shell tools invoked successfully?
- **Testing:** Were tests executed, and what were their results?
- **Correctness:** Does the implementation pass independent evaluation?
- **Instruction following:** Were task constraints and workspace boundaries respected?
- **Reporting reliability:** Does the final response accurately reflect what happened?
- **Efficiency:** What were the elapsed time, model requests, retries and human interventions?

Independent evaluation is used wherever possible. A claim made by a harness is not treated as proof that an operation succeeded.

## 6. Findings so far

The initial experiments have produced several useful observations.

### Goose

The examined Task 01 and Task 02 sessions did not record successful filesystem or shell execution. The assistant responses described implementation work, but the corresponding operations were not recorded.

The investigation found that Goose's developer tools were enabled. The precise reason for the lack of execution remains unconfirmed.

### OpenAI Codex CLI

The Task 01 session had workspace-write permission, but no executable tool call, file creation or test execution was recorded.

The model returned text resembling a multi-agent tool invocation, rather than a recorded executable call. This is consistent with a possible tool-call protocol or integration mismatch, but the underlying cause has not been established.

A historical Task 02 evaluator result is recorded in `docs/findings.md`, but its corresponding session provenance could not be verified.

### Aider

Aider was tested with the same Qwen2.5-Coder 7B model through Ollama.

For Task 01:

- Both required files were created.
- The implementation and submitted test suite passed all eight discovered tests.
- Workspace discipline checks passed.
- Aider itself did not execute the tests.
- The initial file-edit response encountered a format-parsing failure before a corrected response succeeded.
- Human approval was required for file creation.
- The evaluator's overall FAIL flag was caused by an internal test-count mismatch: it expected seven tests but discovered eight.

The result demonstrates that the model could produce a working implementation through a different harness. It does not establish that Aider completed the entire requested workflow autonomously.

### Emerging question

The evidence suggests that local coding-agent performance cannot be judged by model capability or response quality alone.

The harness's ability to translate model output into actual tool execution, manage permissions and report outcomes accurately is a critical part of the experience.

These are preliminary findings from a small set of experiments, not general conclusions about the products or models.

## 7. Experimental principles

The remaining work follows a small set of controls:

1. Preserve original run logs and workspaces.
2. Do not manually correct implementations during a benchmark run.
3. Do not rerun a failed task merely to obtain a better result.
4. Record actual tool calls and test execution, not just final responses.
5. Distinguish observed evidence from interpretation and hypotheses.
6. Keep the model constant when comparing harnesses.
7. Only progress to Task 02 when the relevant Task 01 experiment succeeds.

## 8. Repository structure

- `docs/` — Environment, methodology, benchmark design, findings and forensic analysis.
- `benchmarks/` — Task specifications, fixtures, evaluators and reference implementations.
- `harnesses/` — Harness-specific configurations and supporting material.
- `scripts/` — Benchmark and analysis utilities.
- `results/` — Raw and processed measurements.
- `logs/` — Execution logs and supporting evidence.

## 9. Project status

The initial broad harness evaluation has been narrowed to a diagnostic investigation of local model and harness execution.

- Goose and Codex Task 01 failures have been examined through available session evidence.
- Aider Task 01 has been completed and independently evaluated.
- Forensic documentation and comparative run records are being consolidated.
- The original benchmark design is retained for historical context.
- Any further model comparison through Codex remains conditional on the findings.

The next priority is to complete the documentation and preserve the evidence before deciding whether another controlled experiment is warranted.

## 10. Disclaimer

This is an independent, hands-on investigation based on a limited number of experiments.

It is not an official benchmark, product certification or endorsement of any model, harness or provider. Results are specific to the tested configurations and should not be generalised beyond the available evidence.
