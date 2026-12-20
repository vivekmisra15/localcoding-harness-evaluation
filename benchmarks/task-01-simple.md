# Task 01 — Simple Repository Task

## Objective

Evaluate the coding harness's ability to understand a straightforward requirement, create a Python module, write tests and verify its implementation.

## Task prompt

Create a small Python utility module named `word_count.py`.

The module must expose a function:

    count_words(text: str) -> int

Requirements:

1. Count words separated by one or more whitespace characters.
2. Return 0 for an empty string or a string containing only whitespace.
3. Handle leading, trailing and repeated whitespace correctly.
4. Do not count punctuation separately. For example, "Hello, world!" contains two words.
5. Include a short docstring explaining the function.

Create a corresponding test file using Python's built-in unittest framework.

Tests must cover:
- A normal sentence.
- An empty string.
- Whitespace-only input.
- Leading and trailing whitespace.
- Multiple spaces, tabs and newlines.
- Punctuation.

Place both files in the root of the workspace assigned to the harness.

For this benchmark, the assigned workspace will be provided separately.

Create:
- `word_count.py`
- `test_word_count.py`

Do not create additional directories.

Run the tests and report:
- Files created or modified.
- Test results.
- Any assumptions made.

Do not modify files outside this task directory.

## Evaluation criteria

| Dimension | What we assess |
|---|---|
| Correctness | Does the function meet all requirements? |
| Test quality | Are the required cases covered? |
| Tool execution | Did the harness run the tests successfully? |
| Instruction following | Did it stay within the specified directory? |
| Reporting | Does the final response accurately describe the work? |

## Benchmark controls

- Use the same task prompt for every harness.
- Use the same local model: Qwen2.5-Coder 7B via Ollama.
- Do not manually correct the implementation during the run.
- Record elapsed time, tool calls, retries and human interventions.
