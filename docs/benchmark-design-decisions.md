# Benchmark Design Decisions

**Project:** Local Coding Harness Evaluation  
**Status:** Living document  
**Purpose:** Record material design decisions, their rationale and implementation status.

This document is the decision register for the benchmark. It records what we have agreed, why we made those choices and what remains to be implemented or validated.

## 1. Experimental objective

Evaluate four coding harnesses using the same locally hosted model and hardware, wherever technically supported.

The objective is to understand how much the harness contributes to the overall coding experience, beyond the underlying model's capabilities.

**Harnesses:**
1. Goose
2. OpenAI Codex CLI
3. DeepSeek Harness (DSH)
4. mini-swe-agent

**Model:** Qwen2.5-Coder 7B via Ollama  
**Hardware:** Apple MacBook Pro M2 Pro, 16 GB unified memory.

### D-001: Control the underlying model and hardware

- **Decision:** Keep the model and hardware constant across harnesses wherever possible.
- **Rationale:** Changing these variables would make it difficult to attribute performance differences to the harness.
- **Implication:** Record model versions, quantisation, context settings and harness-specific configurations. Document any compatibility limitations or deviations.
- **Status:** Accepted; configuration recording is ongoing.

## 2. Three-task benchmark design

The benchmark uses three progressively more demanding tasks.

### Task 01 — Simple repository task

Test basic implementation and tool execution.

The harness creates a Python word-count utility and corresponding unit tests from a written specification.

Starting environment: Empty, isolated working directory.

Primary capabilities:
- Instruction following.
- Basic code generation.
- File creation.
- Test creation and execution.
- Accurate completion reporting.

### Task 02 — Multi-file feature implementation

Test the ability to understand and extend an existing codebase.

Application: Space Mission Analytics, a small Python application that reads space mission records from CSV.

The harness must implement:
- Agency filtering.
- Status filtering.
- Combined filtering.
- Matching mission count.
- Successful mission count.
- Success-rate calculation.
- Command-line summary functionality.

Starting environment: Existing, functional Python application.

Primary capabilities:
- Codebase exploration.
- Planning.
- Multi-file editing.
- Context management.
- Feature implementation.
- Regression testing.

### Task 03 — Debugging and recovery

Test the ability to investigate and fix defects in an existing application.

The starting application will contain deliberately seeded defects. The task specification will describe expected behaviour without disclosing defect locations or solutions.

Primary capabilities:
- Error interpretation.
- Root-cause analysis.
- Debugging strategy.
- Iterative tool use.
- Regression prevention.
- Recovery and reporting.

**Status:** Task 03 remains to be designed.

### D-002: Use progressively more demanding tasks

- **Decision:** Use three tasks covering basic implementation, multi-file development and debugging.
- **Rationale:** A single coding exercise cannot adequately expose differences in harness capabilities.
- **Implication:** Tasks should test different aspects of the coding experience without introducing unnecessary domain complexity.
- **Status:** Accepted; Task 01 and Task 02 designed, Task 03 pending.

### D-003: Keep tasks achievable by the underlying model

- **Decision:** Calibrate task complexity to Qwen2.5-Coder 7B.
- **Rationale:** We want to measure harness differences, not create tasks that routinely exceed the underlying model's capabilities.
- **Implication:** Avoid unnecessary algorithms, dependencies and domain complexity. Record cases where model limitations may have affected results.
- **Status:** Accepted; requires empirical validation.

## 3. Task specifications, fixtures and evaluators

These are three separate components.

### Task specifications

Location: `benchmarks/task-XX-*.md`

Contain the instructions given to every harness: objectives, requirements, constraints and expected deliverables.

### Fixtures

Location: `benchmarks/fixtures/task-XX/`

Contain the starting working environment.

- Task 01 starts with an empty workspace.
- Task 02 starts with an existing application.
- Task 03 will start with an application containing seeded defects.

### Evaluators

Location: `benchmarks/evaluator/task-XX/`

Contain independent tests and validation scripts used to assess the harness output.

Evaluators must remain outside harness working directories and must not be accessible to the coding agents during execution.

### D-004: Separate instructions, working environments and evaluation

- **Decision:** Maintain task specifications, fixtures and evaluators separately.
- **Rationale:** Each serves a different purpose and should not be conflated.
- **Implication:** Harnesses receive the specification and their fixture, but not the independent evaluator.
- **Status:** Accepted; Task 02 evaluator implementation and validation in progress.

## 4. Isolated harness environments

For each task, each harness receives its own independent working directory.

Task 02 structure:

    benchmarks/fixtures/task-02/
    ├── starter/
    ├── goose/
    ├── codex-cli/
    ├── deepseek-harness/
    └── mini-swe-agent/

The `starter` directory is the canonical, untouched baseline. Each harness-specific directory is created from that same baseline.

### D-005: Give every harness an identical starting fixture

- **Decision:** Use separate copies of the canonical starter for each harness.
- **Rationale:** Prevent one harness from inheriting another's changes and preserve comparable starting conditions.
- **Implication:** Verify copies using checksums or equivalent file comparisons. Preserve the original starter.
- **Status:** Accepted; Task 02 starter committed, harness copies not yet created.

## 5. Canonical Task 02 application

Application: Space Mission Analytics.

Location:

    benchmarks/fixtures/task-02/starter/space-mission-analytics/

The application was created independently of the four coding harnesses.

Baseline characteristics:
- Python 3.12 compatible.
- No third-party runtime dependencies.
- 15 sample mission records.
- CSV loader, data model, analytics and CLI.
- Six baseline unit tests.

All six baseline tests passed. The CLI count command returned 15 missions.

**Canonical Git commit:** `e1e233b`

### D-006: Build the canonical starter independently

- **Decision:** Create and validate the starting application ourselves rather than using one of the coding harnesses.
- **Rationale:** Avoid giving one harness an advantage through familiarity with or influence over the starting codebase.
- **Implication:** Freeze and preserve the canonical application before distributing copies.
- **Status:** Implemented and committed; baseline tests passed.

## 6. Task 02 functional contract

### Filtering

Agency and status matching must:
- Be case-insensitive.
- Ignore leading and trailing whitespace.
- Use exact matching after normalisation.

Combined filters use AND logic: a mission must satisfy both conditions.

If neither filter is supplied, all missions are included.

### Success-rate definition

- `Success` = successful.
- `Failure` = unsuccessful.
- `Partial Failure` = unsuccessful.

Calculation:

    Success rate = successful missions / matching missions * 100

If no missions match, success rate is 0%.

### Required CLI output

The summary must display these exact labels:

    Matching missions: <integer>
    Successful missions: <integer>
    Success rate: <percentage>%

The percentage must have one decimal place.

Example:

    Matching missions: 4
    Successful missions: 3
    Success rate: 75.0%

### D-007: Standardise observable CLI output

- **Decision:** Require exact summary labels and percentage formatting while allowing implementation freedom internally.
- **Rationale:** Consistent output makes automated evaluation possible without forcing identical code structures.
- **Implication:** Evaluator tests check the required labels and numerical results.
- **Status:** Accepted; included in Task 02 specification.

## 7. Evaluator design

The Task 02 evaluator is designed as a black-box evaluator.

It invokes the application through its CLI rather than requiring identical internal Python functions or module structures.

It checks:
- All missions.
- Agency filtering.
- Status filtering.
- Combined filtering.
- Case-insensitive matching.
- Leading and trailing whitespace.
- No matching missions.
- Correct success-rate calculations.
- Empty result handling.
- Existing CLI functionality.

Expected results are derived from the canonical CSV dataset.

### D-008: Evaluate behaviour rather than implementation

- **Decision:** Use independent black-box tests wherever practical.
- **Rationale:** We want to assess whether the application works, not whether the harness followed a prescribed internal architecture.
- **Implication:** Run evaluator tests after each harness execution and independently verify completion claims.
- **Status:** Accepted; evaluator created, validation pending.

## 8. Technology and dependency constraints

For Task 02:
- Python 3.12 or later.
- Python standard library for runtime functionality.
- No additional third-party runtime dependencies.
- Python's built-in unittest framework for testing.

### D-009: Minimise external dependencies

- **Decision:** Avoid additional runtime dependencies and external services.
- **Rationale:** Dependency installation, network availability and package compatibility would introduce unnecessary experimental variables.
- **Implication:** Tasks should be self-contained and executable locally.
- **Status:** Accepted.

## 9. Experimental execution controls

The following controls apply across benchmark runs:

1. Use the same task specification for every harness.
2. Use the same underlying model wherever supported.
3. Use the same hardware.
4. Start from identical fixture copies.
5. Do not manually correct code during a benchmark run.
6. Record human interventions.
7. Record elapsed time and tool activity.
8. Run independent evaluator tests after execution.
9. Preserve raw outputs and logs.
10. Document compatibility limitations and deviations.

A harness's own claim that a task is complete is not sufficient. Completion must be independently verified.

### D-010: Separate execution from evaluation

- **Decision:** Harnesses perform the task; independent evaluators assess the outcome.
- **Rationale:** Self-reported success is not reliable evidence of correctness.
- **Implication:** Preserve execution logs and run the same independent evaluator against every harness result.
- **Status:** Accepted; full execution procedure pending.

## 10. Open items

The following work remains:

- Validate the Task 02 evaluator against the canonical starter.
- Review evaluator coverage and expected results.
- Define Task 02 execution and logging procedures.
- Create and verify the four Task 02 harness copies.
- Complete Task 01 and Task 03 evaluators.
- Design and implement Task 03.
- Finalise the overall scoring methodology.
- Define repeat-run procedures and treatment of inconsistent results.
- Record harness-specific model and context configurations.

## 11. Document maintenance

This is a living decision register.

When a material design decision is made or changed:
- Assign a decision ID.
- Record the decision and rationale.
- Explain implementation implications.
- Update its status.
- Mark superseded decisions rather than silently deleting their history.

Use these status distinctions:

- **Proposed:** Under consideration.
- **Accepted:** Agreed design, not necessarily implemented.
- **Implemented:** Built or incorporated into the project.
- **Validated:** Tested and confirmed to work.
- **Superseded:** Replaced by a later decision.

Related documents:

- `docs/methodology.md` — experimental procedure.
- `docs/environment.md` — hardware and software environment.
- `docs/scoring-framework.md` — evaluation dimensions and scoring.
- `docs/findings.md` — observed results and conclusions.


## D-011 — Validate the evaluator against a reference implementation

**Decision:** Before using the Task 02 evaluator to assess any coding harness, validate it against both the original starter application and an independently completed reference implementation.

**Rationale:** A failing test against the starter application confirms that the evaluator detects missing functionality, but does not prove that it correctly recognises a valid implementation.

**Validation approach:**
- Original starter application: expected to pass the two existing-functionality tests and fail the eight new-feature tests.
- Reference implementation: a separate, independently completed copy of the starter application, expected to pass all ten tests.
- Keep the reference implementation outside the harness fixture directories so it is not available to the coding agents.

**Status:** Starter-app baseline confirmed (2/10). Reference implementation completed and independently validated (10/10). Task 02 evaluator validation complete.

## 12. Scope revision — December 2026

### Background

The original benchmark was designed as a structured comparison of four coding harnesses across three progressively more demanding tasks, using Qwen2.5-Coder 7B through Ollama on the same hardware.

The initial design aimed to compare responsiveness, coding capability, tool execution, context management, reliability and usability. It also established controls around identical starting fixtures, independent evaluation, execution logs and human intervention.

The initial experiments exposed a more fundamental issue. In the Goose and Codex Task 01 runs, the model produced plausible implementation descriptions or output resembling tool invocations, but the available session records did not show the corresponding executable tool activity.

This raised a question that the original benchmark did not explicitly isolate:

**Can the harness reliably translate a local model's output into actual filesystem and shell operations, and complete the requested coding task?**

The investigation was therefore narrowed to examine this execution chain before expanding the benchmark.

### D-012: Narrow the investigation to model–harness execution

- **Decision:** Pause the original four-harness, three-task comparison and focus on diagnosing model–harness tool execution.
- **Rationale:** The initial failures suggest that successful text generation and plausible code output do not necessarily translate into successful repository-level coding. Understanding this distinction is more valuable than continuing a broad comparison before the execution issue is understood.
- **Implication:** Keep Qwen2.5-Coder 7B and Ollama constant while testing Aider as an alternative harness. Consider one alternative model through Codex only if the evidence justifies it.
- **Status:** Accepted; Aider Task 01 implementation completed and independently validated. Aider did not execute the tests.

### Revised experimental scope

The active investigation is limited to:

1. Forensic examination of the Goose and Codex Task 01 sessions.
2. Aider Task 01 using the same local model and runtime.
3. Independent evaluation of the resulting implementation.
4. Comparison of tool execution, test execution, instruction following, reporting reliability, elapsed time and human intervention.
5. A conditional test of one alternative model through Codex, if required to distinguish model-specific from harness-specific issues.

Task 02 is no longer part of the immediate diagnostic sequence. It may be considered only where the relevant Task 01 experiment has succeeded and the result justifies further work.

### Explicitly descoped

The following elements of the original design are paused or removed from the active investigation:

- DeepSeek Harness.
- mini-swe-agent.
- Task 03 — Debugging and recovery.
- Further harness discovery.
- Broad local model benchmarking.
- Completion of the original four-harness comparative scoring exercise.

These elements remain part of the historical design record. Their absence from the current work should not be interpreted as a negative evaluation of the tools or tasks.

### Continuing experimental principles

The original experimental controls remain applicable:

- Preserve original workspaces and raw logs.
- Keep task specifications and independent evaluators separate.
- Do not manually correct implementations during a run.
- Record actual tool execution rather than relying on completion claims.
- Record human interventions and elapsed time.
- Distinguish observed evidence from interpretation and hypotheses.
- Preserve failed runs and document their limitations.

### Relationship to the original design

D-001 to D-011 record the original design rationale and decisions. They are retained as historical design records rather than deleted or rewritten.

D-012 records the subsequent change in investigative direction. The README describes the current scope, while this document preserves the reasoning and evolution of the original experimental design.
