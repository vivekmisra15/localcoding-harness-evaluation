"""Allow the application to be run with python -m mission_analytics."""

from mission_analytics.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
