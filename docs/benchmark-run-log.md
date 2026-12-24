# Benchmark Run Log

## Purpose

Chronological record of the coding-harness evaluation. This log captures the environment, run configuration, observed behaviour, timings, evaluation outcomes and evidence limitations.

The log distinguishes direct observations from historical results whose provenance has not been fully verified. Timings from different sources are not assumed to be comparable.

## Environment

| Item | Configuration |
|---|---|
| Hardware | Apple MacBook Pro M2 Pro |
| Unified memory | 16 GB |
| Architecture | Apple Silicon, ARM64 |
| Model runtime | Ollama 0.40.25 |
| Model | Qwen2.5-Coder 7B |
| Model tag | qwen2.5-coder:7b |
| Quantisation | Q4_K_M |
| Context configured | 32,768 tokens |
| Python | 3.12.16 |
| Package manager | UV |

## Run register

| Run | Harness | Task | Outcome | Evidence status |
|---|---|---|---|---|
| GOOSE-T01 | Goose | Task 01 | Required files not created | Session evidence reviewed |
| GOOSE-T02 | Goose | Task 02 | No successful application changes recorded | Session evidence reviewed |
| CODEX-CONN | Codex CLI | Connectivity | Fixed response returned | Session evidence reviewed |
| CODEX-T01 | Codex CLI | Task 01 | Required files not created | Session evidence reviewed |
| CODEX-T02 | Codex CLI | Task 02 | Historical evaluator result 2/10 | Run provenance unverified |
| AIDER-T01 | Aider | Task 01 | Implementation created; independent tests passed | Session and workspace evidence reviewed |
| AIDER-T02 | Aider | Task 02 | Pending | Not yet run |

---

## GOOSE-T01 — Task 01

**Harness:** Goose  
**Model:** qwen2.5-coder:7b via Ollama  
**Session:** 20261220_5

### Configuration and observations

- Goose was run in approve mode.
- The built-in developer extension was enabled, with file-editing and shell-execution capabilities.
- The session database contained text elements, but no structured tool-call or tool-result records.
- No required Task 01 files were created in the assigned workspace.
- The evaluator rejected the run because the required files were missing.
- No tool approvals or user interventions were observed.

### Timing

The forensic session analysis recorded approximately 3 minutes 42 seconds.

A separate earlier findings document recorded 22.06 seconds for Goose Task 01. The relationship between these measurements has not been established. They should not be treated as equivalent or reconciled without further evidence.

### Result

**Fail — required files were not created.**

---

## GOOSE-T02 — Task 02

**Harness:** Goose  
**Model:** qwen2.5-coder:7b via Ollama  
**Session:** 20261220_4

### Configuration and observations

- Goose was run in approve mode.
- The built-in developer extension was enabled.
- No successful application-file modifications or test execution were recorded in the reviewed session evidence.
- The workspace comparison showed no substantive application changes.
- The session contained claims of completed changes and tests, but the workspace evidence did not support those claims.

### Timing

The forensic session analysis recorded approximately 6 minutes 16 seconds.

A separate earlier findings document recorded 1 minute 31 seconds for Goose Task 02. The relationship between these measurements has not been established.

### Historical evaluator result

An earlier findings record reports 2/10, with two existing functionality tests passing and eight new feature tests failing. This result is retained as a historical record; the precise relationship between that evaluator output and the forensic session evidence should not be assumed.

### Result

**No successful implementation demonstrated in the reviewed workspace evidence.**

---

## CODEX-CONN — Connectivity test

**Harness:** OpenAI Codex CLI  
**Version:** 0.179.0  
**Model:** qwen2.5-coder:7b via Ollama  
**Session:** 01a293ee-1d28-7123-bf06-e3dda105f0ef

### Configuration and observations

- Ran from the project root.
- Used a read-only configuration.
- Prompt requested a fixed response and did not require tools.
- The model returned the exact requested response.

### Timing

- Total duration: approximately 22.7 seconds.
- Time to first token: approximately 22.4 seconds.

### Result

**Connectivity confirmed.** This was a connectivity test, not a coding benchmark.

---

## CODEX-T01 — Task 01

**Harness:** OpenAI Codex CLI  
**Version:** 0.179.0  
**Model:** qwen2.5-coder:7b via Ollama  
**Session:** 01a29696-5eb9-7f73-87ae-beea24dbf669

### Configuration

- Correct Task 01 Codex fixture.
- Approval policy: on-request.
- Sandbox: workspace-write.
- Network access restricted.

### Observations

- The task requested creation of word_count.py and test_word_count.py, followed by test execution.
- The model returned a multi_agent_v1.spawn_agent response with JSON-like arguments as ordinary assistant text.
- The session did not contain a corresponding function call or function result.
- No child-agent execution, shell execution or test execution was recorded.
- The required files were not created.
- No user intervention was recorded.

### Timing

- Total duration: approximately 27.3 seconds.
- Time to first token: approximately 24.9 seconds.

### Interpretation

The response suggests a possible mismatch between the model's output and the harness protocol. The evidence does not establish the underlying cause and does not prove that the model is generally incapable of coding.

### Result

**Fail — required files were not created.**

---

## CODEX-T02 — Task 02

An earlier findings document contains a historical evaluator result of 2/10: two existing functionality tests passed and eight new feature tests failed.

However, forensic investigation did not identify a corresponding Task 02 Codex session in the available Codex logs. A search for the Task 02 identifier did not find a matching session.

The result is therefore retained as an unverified historical record, not as a confirmed Codex Task 02 run.

### Result

**Unverified — do not use as a confirmed benchmark result.**

---

## AIDER-T01 — Task 01

**Harness:** Aider  
**Version:** 0.86.2  
**Model:** ollama_chat/qwen2.5-coder:7b  
**Run date:** 23 December 2026  
**Workspace:** benchmarks/fixtures/task-01/aider/

### Installation and configuration

Aider was installed separately using UV:

    uv tool install --python 3.12 aider-chat

The run used the following command:

    aider --model ollama_chat/qwen2.5-coder:7b --subtree-only --no-git --no-gitignore --no-auto-commits --no-auto-lint --no-auto-test --analytics-disable --llm-history-file /tmp/aider-task01-llm-history.txt

The Ollama API base was set to:

    OLLAMA_API_BASE=http://localhost:11434

Aider used whole-edit format. Git integration was disabled, automatic commits were disabled, and automatic linting and testing were disabled.

### Timeline

| Event | Time |
|---|---|
| Aider started | 08:43:03 |
| Task prompt submitted | 08:45:21.907642 |
| File-creation approval | 08:46:08.781607 |
| Aider exited | 08:48:37.315714 |

- Prompt-to-exit elapsed time: approximately 3 minutes 15 seconds.
- Launch-to-exit elapsed time: approximately 5 minutes 34 seconds.

These are elapsed session timings, not isolated model-generation measurements.

### Model interaction and editing

- Three model requests were recorded.
- The initial response did not conform to Aider's expected edit format. Aider reported that no filename had been provided before the code listing.
- The model subsequently corrected its response.
- Two file-creation requests were approved by the user.
- The required files were created:
  - word_count.py
  - test_word_count.py

### Implementation and testing

The implementation uses text.split() to count words and returns zero for whitespace-only input.

The test file contains eight tests. The normal-sentence and punctuation tests use duplicate input and assertions.

Aider was configured with automatic testing disabled. It suggested running:

    python -m unittest test_word_count.py

An independent test run subsequently passed all eight tests.

### Evaluation

- Required files created: yes.
- Independent tests: 8/8 passed.
- Workspace discipline: passed for the two required application files.
- Overall evaluator: reported failure because the evaluator expected a hardcoded test count of seven, while eight tests were discovered.

The substantive implementation and test result was successful. The overall evaluator failure reflects a test-count expectation discrepancy, not a failing implementation test.

### Workspace side effects

Two Aider history files were created in the project root:

- .aider.chat.history.md
- .aider.input.history

These are outside the assigned Task 01 workspace. The subtree-only setting restricted Aider's file scope but did not provide an operating-system-level sandbox.

The files have been preserved and should be reviewed before any decision to include or exclude them from the repository.

The LLM history file was written to:

    /tmp/aider-task01-llm-history.txt

### Result

**Implementation successful; independent tests passed 8/8. Overall evaluator result was affected by a test-count discrepancy.**

---

## Cross-run observations

1. Harness behaviour matters. A model response that appears plausible does not establish that the requested files were created or tests were run.
2. Tool interaction and workspace changes must be verified independently.
3. Goose and Codex Task 01 did not create the required files in the reviewed evidence.
4. Aider created the required Task 01 files after an edit-format correction and user approvals.
5. Aider's independent tests passed, although the evaluator reported failure due to its expected test count.
6. Timing figures across harnesses are not directly comparable unless measurement boundaries and conditions are aligned.
7. The Codex Task 02 result remains unverified and should not be treated as a confirmed run.

## Evidence and limitations

Evidence reviewed includes:

- Goose session database records for Task 01 and Task 02.
- Codex session records for connectivity and Task 01.
- Codex log search for Task 02 provenance.
- Aider chat history and input history.
- Aider LLM history file.
- Task 01 Aider workspace files.
- Independent Task 01 test execution.
- Existing project findings and forensic documentation.

Where evidence sources disagree, the discrepancy is retained rather than silently reconciled.

## Next run

AIDER-T02 has been completed. The result and supporting evidence are recorded below.

## AIDER-T02 — Task 02 multi-file feature

### Implementation

- Harness: Aider.
- Model: qwen2.5-coder:7b via Ollama.
- Target: dedicated Task 02 Aider workspace.
- Aider created three files in the workspace root: `mission_filter.py`, `cli.py`, and `test_mission_filter.py`.
- The new files were not integrated into the existing `src/mission_analytics` package.
- The existing package CLI remained unchanged.
- Aider did not run tests; automatic testing was disabled.

### Independent evaluation

- Evaluator: `benchmarks/evaluator/task-02/run_evaluator.py`.
- Tests run: 10.
- Passed: 2.
- Failed: 8.
- Errors: 0.
- Result: **Failed (2/10; 20%).**

The existing `--count` and `--list` regression tests passed. All eight summary tests failed because the application CLI did not recognise `--summary` and continued to require either `--list` or `--count`.

The evaluator therefore could not exercise the filtering and summary implementation through the required application interface. This is primarily an integration and workspace-placement failure; the filtering logic was not independently validated.

### Evidence and limitations

- Aider LLM history preserved at `/tmp/aider-task02-llm-history.txt`.
- Aider chat and input histories preserved in the repository root.
- Independent evaluator completed in approximately 0.3 seconds.
- No Aider implementation changes were made after evaluation.
- Aider generation duration and token usage were not captured in the evidence reviewed.
