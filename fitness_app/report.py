"""Workout report for the FitnessTracker.

The calculation of totals and the presentation of the report are kept
in separate functions, so each one has a single reason to change.
"""
import json
from dataclasses import asdict, dataclass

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


def format_summary(summary, export_format):
    """Present a summary as text, CSV or JSON."""
    if export_format == "text":
        return (f"Workouts: {len(summary.rows)}\n"
                f"Total distance: {round(summary.total_distance_km, 2)} km\n"
                f"Total calories: {round(summary.total_calories)} kcal")
    if export_format == "csv":
        lines = ["date,activity,distance_km,calories"]
        for row in summary.rows:
            lines.append(f"{row.date},{row.activity},"
                         f"{row.distance_km},{row.calories}")
        return "\n".join(lines) + "\n"
    if export_format == "json":
        return json.dumps([asdict(row) for row in summary.rows])
    raise ValueError(f"Unknown export format: {export_format}")


def build_report(workouts, weight_kg, export_format):
    """Build a workout report in the requested format."""
    summary = summarise_workouts(workouts, weight_kg)
    return format_summary(summary, export_format)
