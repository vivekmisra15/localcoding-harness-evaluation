"""Basic analytics for space mission records."""

from collections import Counter

from mission_analytics.models import Mission


def total_missions(missions: list[Mission]) -> int:
    """Return the total number of missions."""
    return len(missions)


def count_by_status(missions: list[Mission]) -> dict[str, int]:
    """Return mission counts grouped by status."""
    return dict(Counter(mission.status for mission in missions))


def filter_missions(
    missions: list[Mission],
    agency: str | None = None,
    status: str | None = None,
) -> list[Mission]:
    """Filter missions by agency and/or status."""
    filtered = missions

    if agency is not None:
        agency_filter = agency.strip().casefold()
        filtered = [
            mission
            for mission in filtered
            if mission.agency.strip().casefold() == agency_filter
        ]

    if status is not None:
        status_filter = status.strip().casefold()
        filtered = [
            mission
            for mission in filtered
            if mission.status.strip().casefold() == status_filter
        ]

    return filtered


def mission_summary(missions: list[Mission]) -> tuple[int, int, float]:
    """Return matching count, successful count and success rate."""
    matching = len(missions)

    successful = sum(
        1 for mission in missions
        if mission.status.strip().casefold() == "success"
    )

    success_rate = (successful / matching * 100) if matching else 0.0

    return matching, successful, success_rate
