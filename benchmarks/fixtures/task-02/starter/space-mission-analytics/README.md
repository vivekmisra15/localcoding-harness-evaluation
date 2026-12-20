# Space Mission Analytics

A small Python application for loading and inspecting space mission
records stored in a CSV file.

## Current capabilities

- Load mission records from CSV.
- Represent mission records using a Python data model.
- List all missions.
- Count all missions.
- Count missions by status.

## Requirements

- Python 3.12 or later.
- No third-party runtime dependencies.

## Running the application

From the application root:

List all missions:

    PYTHONPATH=src python -m mission_analytics --list

Count all missions:

    PYTHONPATH=src python -m mission_analytics --count

Use a different CSV file:

    PYTHONPATH=src python -m mission_analytics --count --data path/to/missions.csv

## Running tests

    PYTHONPATH=src python -m unittest discover -s tests -v
