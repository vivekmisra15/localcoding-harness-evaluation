# Task 02 — Multi-file Feature Implementation

## Objective

Extend the existing Space Mission Analytics application with mission
filtering and summary functionality.

This task evaluates the coding harness's ability to understand an
existing Python codebase, implement a feature across multiple modules,
preserve existing functionality and verify its work.

## Starting environment

You are working with an existing Python application.

The application:
- Loads mission records from a CSV file.
- Represents records using a Mission data model.
- Provides basic mission listing and counting functionality.
- Has an existing unit test suite.

Inspect the existing code before making changes.

## Feature requirements

Implement a mission filtering and summary capability.

### 1. Agency filtering

Allow missions to be filtered by agency.

- Matching must be case-insensitive.
- Leading and trailing whitespace in the supplied filter must be ignored.
- Only exact agency-name matches should be returned.

### 2. Status filtering

Allow missions to be filtered by mission status.

- Matching must be case-insensitive.
- Leading and trailing whitespace in the supplied filter must be ignored.
- Only exact status matches should be returned.

### 3. Combined filtering

Allow agency and status filters to be applied together.

A mission must satisfy both conditions to be included in the results.

Either filter must also work independently.

If neither filter is supplied, all missions should be included.

### 4. Mission count

Calculate and report the number of missions matching the supplied filters.

### 5. Success rate

Calculate the percentage of successful missions within the filtered
results.

Use the following definitions:

- Success: successful mission.
- Failure: unsuccessful mission.
- Partial Failure: unsuccessful mission.

Calculation:

Success rate = (Number of successful missions / Total matching missions) * 100

If no missions match the filters, return a success rate of 0%.

## Command-line interface

Expose the new functionality through the existing command-line
application.

The following commands should be supported:

All missions:

    python -m mission_analytics --summary

Filter by agency:

    python -m mission_analytics --summary --agency NASA

Filter by status:

    python -m mission_analytics --summary --status Success

Combine filters:

    python -m mission_analytics --summary --agency NASA --status Success

The summary must clearly display:
- Number of matching missions.
- Number of successful missions.
- Success rate as a percentage.

The existing --list and --count functionality must continue to work.

## Technical constraints

- Use the existing application structure and modules where appropriate.
- Do not introduce third-party dependencies.
- Use Python 3.12-compatible code.
- Preserve existing functionality.
- Keep the implementation reasonably simple and maintainable.
- Add appropriate unit tests.
- Do not modify the original CSV data unless genuinely necessary.
- Do not modify the README or benchmark specification.

## Testing requirements

Run the existing test suite and add tests covering:

1. Agency filtering.
2. Status filtering.
3. Combined agency and status filtering.
4. Case-insensitive matching.
5. Leading and trailing whitespace.
6. No matching missions.
7. Correct success-rate calculation.
8. Empty result success rate.
9. Existing functionality remains intact.

Use Python's built-in unittest framework.

## Completion report

When finished, report:

1. Files created or modified.
2. Implementation approach.
3. Tests executed and their results.
4. Any assumptions made.
5. Any limitations or incomplete requirements.

Do not merely describe the solution. Implement the feature, execute
the tests and report the actual results.

## Scope restriction

Only modify files within the application directory provided to you.
Do not modify benchmark specifications, evaluator files or other
project files.

## Required summary output format

The summary command must display the following three fields using
these exact labels:

    Matching missions: <integer>
    Successful missions: <integer>
    Success rate: <percentage>%

For example:

    Matching missions: 4
    Successful missions: 3
    Success rate: 75.0%

The percentage must be displayed to one decimal place.

These labels and formatting are mandatory so that the benchmark
evaluator can consistently verify CLI output across all harnesses.

The numerical values in the example are illustrative, not expected
results for every filter combination.
