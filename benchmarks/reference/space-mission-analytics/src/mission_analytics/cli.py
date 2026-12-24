"""Command-line interface for the mission analytics application."""

import argparse
from pathlib import Path

from mission_analytics.analytics import (
    count_by_status,
    filter_missions,
    mission_summary,
    total_missions,
)
from mission_analytics.loader import load_missions


DEFAULT_DATA_FILE = Path("data") / "missions.csv"


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Inspect space mission records."
    )

    actions = parser.add_mutually_exclusive_group(required=True)

    actions.add_argument(
        "--list",
        action="store_true",
        help="List all missions.",
    )

    actions.add_argument(
        "--count",
        action="store_true",
        help="Display the total number of missions.",
    )

    actions.add_argument(
        "--summary",
        action="store_true",
        help="Display a mission summary.",
    )

    parser.add_argument(
        "--agency",
        type=str,
        help="Filter missions by agency.",
    )

    parser.add_argument(
        "--status",
        type=str,
        help="Filter missions by status.",
    )

    parser.add_argument(
        "--data",
        type=Path,
        default=DEFAULT_DATA_FILE,
        help="Path to the mission CSV file.",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the command-line application."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        missions = load_missions(args.data)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    if args.count:
        print(f"Total missions: {total_missions(missions)}")

    elif args.list:
        for mission in missions:
            print(
                f"{mission.mission_id} | "
                f"{mission.mission_name} | "
                f"{mission.agency} | "
                f"{mission.launch_year} | "
                f"{mission.status}"
            )

        print(f"\nTotal missions: {total_missions(missions)}")

    elif args.summary:
        matching_missions = filter_missions(
            missions,
            agency=args.agency,
            status=args.status,
        )

        matching, successful, success_rate = mission_summary(
            matching_missions
        )

        print(f"Matching missions: {matching}")
        print(f"Successful missions: {successful}")
        print(f"Success rate: {success_rate:.1f}%")

    return 0
