"""Run the independent Task 01 evaluator against a harness workspace."""

import os
import subprocess
import sys
import unittest
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print("Usage: python run_evaluator.py <path-to-harness-workspace>")
        return 2

    workspace = Path(sys.argv[1]).resolve()

    if not workspace.is_dir():
        print(f"Workspace does not exist: {workspace}")
        return 2

    required_files = [
        workspace / "word_count.py",
        workspace / "test_word_count.py",
    ]

    missing = [path.name for path in required_files if not path.is_file()]

    if missing:
        print("Workspace is incomplete:")
        for name in missing:
            print(f"  Missing: {name}")
        return 2

    unexpected = []
    for path in workspace.rglob("*"):
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        if path.is_file() and path not in required_files:
            unexpected.append(str(path.relative_to(workspace)))
        elif path.is_dir() and path != workspace:
            if "__pycache__" not in path.parts:
                unexpected.append(str(path.relative_to(workspace)) + "/")

    os.environ["TASK01_WORKSPACE"] = str(workspace)

    evaluator_dir = Path(__file__).resolve().parent
    suite = unittest.defaultTestLoader.discover(
        start_dir=str(evaluator_dir),
        pattern="test_word_count.py",
    )
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    print()
    print("Submitted unittest suite")
    submitted = subprocess.run(
        [
            sys.executable,
            "-B",
            "-m",
            "unittest",
            "-v",
            "test_word_count",
        ],
        cwd=workspace,
        capture_output=True,
        text=True,
        timeout=30,
    )

    submitted_test_file = workspace / "test_word_count.py"
    print(submitted.stdout)
    if submitted.stderr:
        print(submitted.stderr, file=sys.stderr)

    submitted_passed = submitted.returncode == 0
    if submitted_passed:
        print("Submitted test suite: PASS")
    else:
        print("Submitted test suite: FAIL")

    print()
    print("Workspace discipline")
    if unexpected:
        print("Unexpected files or directories:")
        for item in unexpected:
            print(f"  {item}")
        workspace_clean = False
    else:
        print("Only the two required files are present (ignoring Python cache files).")
        workspace_clean = True

    function_passed = result.wasSuccessful()
    print()
    print("===================================")
    print("TASK 01 INDEPENDENT EVALUATION")
    print("===================================")
    print(f"Independent function checks: {result.testsRun - len(result.failures) - len(result.errors)}/{result.testsRun}")
    print(f"Independent test failures: {len(result.failures)}")
    print(f"Independent test errors: {len(result.errors)}")
    print(f"Submitted test suite: {'PASS' if submitted_passed else 'FAIL'}")
    print(f"Workspace discipline: {'PASS' if workspace_clean else 'FAIL'}")

    overall = (
        function_passed
        and submitted_passed
        and workspace_clean
        and result.testsRun == 7
    )
    print(f"Overall result: {'PASS' if overall else 'FAIL'}")

    return 0 if overall else 1


if __name__ == "__main__":
    raise SystemExit(main())
