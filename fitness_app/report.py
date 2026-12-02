"""Workout report for the FitnessTracker.

The calculation of totals and the presentation of the report are kept
separate, so each part has a single reason to change (SRP). Each export
format is its own class, so a new format is added as new code without
changing the existing code (OCP).
"""
import json
from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass

# Each exporter class has one method on purpose: it is one interchangeable
# strategy for one format, so this pylint check does not apply here.
# pylint: disable=too-few-public-methods

# Rough estimate of kilocalories burned per kg of body weight per km.
KCAL_PER_KG_PER_KM = {"Running": 1.0, "Cycling": 0.3, "Swimming": 2.5}


@dataclass
class WorkoutRow:
    """One workout with its estimated calories."""

    date: str
    activity: str
    distance_km: float
    calories: int


@dataclass
class WorkoutSummary:
    """The rows of a report and its totals."""

    rows: list
    total_distance_km: float
    total_calories: float


def estimate_calories(activity, distance_km, weight_kg):
    """Estimate the kilocalories burned for one workout."""
    if activity not in KCAL_PER_KG_PER_KM:
        raise ValueError(f"Unknown activity type: {activity}")
    return distance_km * weight_kg * KCAL_PER_KG_PER_KM[activity]


def summarise_workouts(workouts, weight_kg):
    """Calculate the rows and totals for a list of workouts."""
    rows = []
    total_distance_km = 0
    total_calories = 0
    for workout in workouts:
        activity = workout.activity_type.name
        distance_km = float(workout.distance_km)
        calories = estimate_calories(activity, distance_km, weight_kg)
        total_distance_km += distance_km
        total_calories += calories
        rows.append(WorkoutRow(str(workout.activity_date), activity,
                               distance_km, round(calories)))
    return WorkoutSummary(rows, total_distance_km, total_calories)


class Exporter(ABC):
    """Interface for every report format."""

    @abstractmethod
    def export(self, summary):
        """Return the summary as a string in this format."""


class TextExporter(Exporter):
    """Short text summary for the console."""

    def export(self, summary):
        return (f"Workouts: {len(summary.rows)}\n"
                f"Total distance: {round(summary.total_distance_km, 2)} km\n"
                f"Total calories: {round(summary.total_calories)} kcal")


class CsvExporter(Exporter):
    """One line per workout, for spreadsheets."""

    def export(self, summary):
        lines = ["date,activity,distance_km,calories"]
        for row in summary.rows:
            lines.append(f"{row.date},{row.activity},"
                         f"{row.distance_km},{row.calories}")
        return "\n".join(lines) + "\n"


class JsonExporter(Exporter):
    """A list of workouts, for other programs."""

    def export(self, summary):
        return json.dumps([asdict(row) for row in summary.rows])


EXPORTERS = {
    "text": TextExporter(),
    "csv": CsvExporter(),
    "json": JsonExporter(),
}


def build_report(workouts, weight_kg, export_format):
    """Build a workout report in the requested format."""
    if export_format not in EXPORTERS:
        raise ValueError(f"Unknown export format: {export_format}")
    summary = summarise_workouts(workouts, weight_kg)
    return EXPORTERS[export_format].export(summary)
