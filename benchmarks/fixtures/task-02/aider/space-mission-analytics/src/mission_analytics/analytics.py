"""Basic analytics for space mission records."""

from collections import Counter

from mission_analytics.models import Mission


def total_missions(missions: list[Mission]) -> int:
    """Return the total number of missions."""

    return len(missions)


def count_by_status(missions: list[Mission]) -> dict[str, int]:
    """Return mission counts grouped by status."""

    return dict(Counter(mission.status for mission in missions))
