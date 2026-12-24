"""Data models used by the mission analytics application."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Mission:
    """Represent one space mission."""

    mission_id: str
    mission_name: str
    agency: str
    launch_year: int
    status: str
