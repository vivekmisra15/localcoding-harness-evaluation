# Benchmark Design Decisions

**Project:** Local Coding Harness Evaluation  
**Status:** Living document  
**Purpose:** Record intentional design decisions, their rationale and
the implications for benchmark execution.

This document is the source of truth for deliberate choices made when
designing the benchmark. It should be updated whenever a material
design decision is made or an existing decision is changed.

---

## 1. Overall experimental objective

Evaluate how different coding harnesses perform when using the same
locally hosted language model on the same hardware.

The objective is to understand how much the coding harness contributes
to the overall coding experience, independently of the underlying
model as far as practical.

The four harnesses are:

1. Goose
2. OpenAI Codex CLI
3. DeepSeek Harness (DSH)
4. mini-swe-agent

The underlying model is Qwen2.5-Coder 7B through Ollama.

Hardware: Apple MacBook Pro M2 Pro, 16 GB unified memory.

### Design rationale

Changing the model or hardware between harnesses would introduce
confounding variables. We therefore aim to keep these constant.

Any harness that cannot use the same model or equivalent configuration
must have that compatibility limitation documented.

---

## 2. Three-task benchmark design

The benchmark uses three progressively more demanding tasks.

### Task 01 — Simple repository task

Objective: Evaluate basic implementation and tool execution.

The harness must create a small Python word-count utility and its
unit tests from a written specification.

Starting environment: Empty, isolated working directory.

Primary capabilities assessed:
- Instruction following
- Basic code generation
- File creation
- Test creation and execution
- Accurate completion reporting

### Task 02 — Multi-file feature implementation

Objective: Evaluate the ability to understand and extend an existing
codebase.

Application: Space Mission Analytics, a small Python application
that reads space mission records from CSV.

The harness must add:
- Agency filtering
- Status filtering
- Combined filtering
- Matching mission count
- Successful mission count
- Success-rate calculation
- Command-line summary functionality

Starting environment: Existing, functional Python application.

Primary capabilities assessed:
- Codebase exploration
- Planning
- Multi-file editing
- Context management
- Feature implementation
- Regression testing

### Task 03 — Debugging and recovery

Objective: Evaluate the ability to investigate and fix defects in an
existing application.

The starting application will contain deliberately introduced,
documented defects.

The task specification will describe the expected application
behaviour but will not disclose the defect locations or solutions.

Primary capabilities assessed:
- Error interpretation
- Root-cause analysis
- Debugging strategy
- Iterative tool use
- Regression prevention
- Recovery and reporting

Task 03 remains to be designed and implemented.

---

## 3. Task specifications, fixtures and evaluators

These three components serve different purposes.

### Task specifications

Location:

    benchmarks/task-XX-*.md

Purpose:

Provide the instructions, requirements, constraints and expected
deliverables given to every coding harness.

The same task specification must be used for all four harnesses.

### Fixtures

Location:

    benchmarks/fixtures/task-XX/

Purpose:

Provide the starting working environment for each harness.

Fixtures may be empty or contain an existing application, depending
on the nature of the task.

Task 01:
- Starts with an empty working directory.
- Tests implementation from scratch.

Task 02:
- Starts with an existing Python application.
- Tests modification and extension of an existing codebase.

Task 03:
- Will start with an existing application containing seeded defects.

### Evaluators

Location:

    benchmarks/evaluator/task-XX/

Purpose:

Independently verify whether the harness completed the task correctly.

Evaluators are maintained separately from harness working directories.
Harnesses must not have access to evaluator tests or expected solutions
during benchmark execution.

---

## 4. Isolated execution environments

Each harness receives its own independent working directory.

For Task 02, the intended structure is:

    benchmarks/fixtures/task-02/
    ├── starter/
    ├── goose/
    ├── codex-cli/
    ├── deepseek-harness/
    └── mini-swe-agent/

The starter directory is the canonical, untouched baseline.

Each harness-specific directory must be created from the same
canonical starter version.

### Rationale

- Prevent one harness from inheriting another's changes.
- Ensure identical starting conditions.
- Preserve an untouched reference implementation.
- Enable independent inspection and evaluation.

Copies should be verified using checksums or equivalent file
comparisons before execution.

---

## 5. Canonical starter application

Task 02 uses a synthetic application created specifically for
this benchmark.

Application: Space Mission Analytics.

Location:

    benchmarks/fixtures/task-02/starter/space-mission-analytics/

The application was created and validated independently of the
four coding harnesses.

Baseline characteristics:
- Python 3.12 compatible.
- No third-party runtime dependencies.
- 15 sample mission records.
- Existing CSV loader, data model, analytics and CLI.
- Six baseline unit tests.

The baseline test suite passed before the application was committed.

Git commit:

    e1e233b

### Rationale

The starter application must not be created by one of the harnesses.
Otherwise, that harness could have an unfair advantage through
familiarity with the starting codebase.

---

## 6. Task 02 functional decisions

### Filtering

Agency and status matching must:
- Be case-insensitive.
- Ignore leading and trailing whitespace.
- Use exact matching after normalisation.

Combined filters use AND logic: a mission must satisfy both
conditions.

If no filter is supplied, all missions are included.

### Success-rate definition

- Success = successful.
- Failure = unsuccessful.
- Partial Failure = unsuccessful.

Calculation:

    Success rate = successful missions / matching missions * 100

If no missions match, success rate is 0%.

### CLI output contract

The summary must display these exact labels:

    Matching missions: <integer>
    Successful missions: <integer>
    Success rate: <percentage>%

The percentage must have one decimal place.

Example:

    Matching missions: 4
    Successful missions: 3
    Success rate: 75.0%

### Rationale

The internal implementation is left to the harness, but observable
behaviour and output labels are standardised to allow consistent
automated evaluation.

---

## 7. Evaluator design

The Task 02 evaluator is designed as a black-box evaluator.

It invokes the application through its command-line interface rather
than requiring all harnesses to implement identical internal Python
functions or module structures.

The evaluator checks:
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

The evaluator is maintained outside the harness working directories.

### Rationale

We want to test actual application behaviour rather than enforce
one particular implementation.

---

## 8. Technology and dependency constraints

For the Task 02 application:

- Python 3.12 or later.
- Python standard library for runtime functionality.
- No additional third-party dependencies.
- Existing unittest framework for tests.

### Rationale

Avoid introducing dependency installation, network access or package
compatibility as additional variables in the coding benchmark.

---

## 9. Experimental discipline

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

A harness's own claim that a task is complete is not sufficient.
Completion must be independently verified.

---

## 10. Design principles

The benchmark follows these principles:

### Measure the harness, not just the model

Tasks should expose differences in planning, tool use, context
management, coding and recovery.

### Keep tasks achievable

The underlying Qwen2.5-Coder 7B model must be capable of attempting
the tasks. Avoid unnecessary domain complexity.

### Standardise observable behaviour

Allow implementation freedom while defining objective acceptance
criteria.

### Preserve reproducibility

Use fixed datasets, isolated copies and recorded configurations.

### Separate execution from evaluation

Harnesses perform the work. Independent evaluators assess the result.

### Record decisions as the project evolves

Material changes to task scope, evaluator behaviour, experimental
controls or scoring must be documented with their rationale.

---

## 11. Open design items

The following remain to be completed:

- Finalise and validate the Task 02 evaluator.
- Define the Task 02 harness execution and logging procedure.
- Design Task 03 and its seeded defects.
- Build Task 01 and Task 03 independent evaluators.
- Finalise the complete benchmark scoring methodology.
- Define repeat-run procedures and treatment of inconsistent results.
- Define how harness-specific model and context configurations
  will be recorded.

