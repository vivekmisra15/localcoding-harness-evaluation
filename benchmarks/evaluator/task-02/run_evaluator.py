"""Run the Task 02 evaluator against a selected application directory."""

import os
import sys
import unittest
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print(
            "Usage: python run_evaluator.py "
            "<path-to-space-mission-analytics>"
        )
        return 2

    app_dir = Path(sys.argv[1]).resolve()

    required_files = [
        app_dir / "pyproject.toml",
        app_dir / "src" / "mission_analytics" / "__main__.py",
        app_dir / "data" / "missions.csv",
    ]

    missing = [str(path) for path in required_files if not path.is_file()]

    if missing:
        print("Application directory is incomplete:")
        for path in missing:
            print(f"  Missing: {path}")
        return 2

    os.environ["BENCHMARK_APP_DIR"] = str(app_dir)

    test_dir = Path(__file__).resolve().parent
    suite = unittest.defaultTestLoader.discover(
        start_dir=str(test_dir),
        pattern="test_cli.py",
    )

    result = unittest.TextTestRunner(verbosity=2).run(suite)

    print()
    print("===================================")
    print("TASK 02 INDEPENDENT EVALUATION")
    print("===================================")
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Successful: {result.wasSuccessful()}")

    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
