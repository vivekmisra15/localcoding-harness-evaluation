"""Functions for loading mission records from CSV files."""

import csv
from pathlib import Path

from mission_analytics.models import Mission


REQUIRED_COLUMNS = {
    "mission_id",
    "mission_name",
    "agency",
    "launch_year",
    "status",
}


def load_missions(file_path: str | Path) -> list[Mission]:
    """Load mission records from a CSV file."""

    path = Path(file_path)

    with path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        if reader.fieldnames is None:
            raise ValueError("CSV file is missing its header row.")

        missing_columns = REQUIRED_COLUMNS - set(reader.fieldnames)
        if missing_columns:
            missing = ", ".join(sorted(missing_columns))
            raise ValueError(f"CSV file is missing required columns: {missing}")

        missions = []

        for row in reader:
            try:
                mission = Mission(
                    mission_id=row["mission_id"].strip(),
                    mission_name=row["mission_name"].strip(),
                    agency=row["agency"].strip(),
                    launch_year=int(row["launch_year"]),
                    status=row["status"].strip(),
                )
            except (AttributeError, TypeError, ValueError) as error:
                raise ValueError(
                    f"Invalid mission record in CSV file: {row}"
                ) from error

            missions.append(mission)

    return missions
