"""Unit tests for the workout report."""
from datetime import date
from decimal import Decimal

from django.test import SimpleTestCase

from .models import ActivityType, WorkoutLog
from .report import build_report


def make_workouts():
    """Return three unsaved workouts, one of each activity type."""
    running = ActivityType(name="Running")
    cycling = ActivityType(name="Cycling")
    swimming = ActivityType(name="Swimming")
    return [
        WorkoutLog(activity_date=date(2026, 11, 28),
                   distance_km=Decimal("5.00"), activity_type=running),
        WorkoutLog(activity_date=date(2026, 11, 30),
                   distance_km=Decimal("10.00"), activity_type=cycling),
        WorkoutLog(activity_date=date(2026, 12, 1),
                   distance_km=Decimal("1.50"), activity_type=swimming),
    ]


class BuildReportTests(SimpleTestCase):
    """Tests for the text, CSV and JSON reports."""

    def test_text_report_shows_totals(self):
        report = build_report(make_workouts(), 80, "text")
        self.assertEqual(
            report,
            "Workouts: 3\n"
            "Total distance: 16.5 km\n"
            "Total calories: 940 kcal",
        )

    def test_csv_report_has_header_and_one_row_per_workout(self):
        report = build_report(make_workouts(), 80, "csv")
        self.assertEqual(
            report,
            "date,activity,distance_km,calories\n"
            "2026-11-28,Running,5.0,400\n"
            "2026-11-30,Cycling,10.0,240\n"
            "2026-12-01,Swimming,1.5,300\n",
        )

    def test_json_report_lists_each_workout(self):
        report = build_report(make_workouts(), 80, "json")
        self.assertIn('"activity": "Swimming"', report)
        self.assertIn('"calories": 400', report)

    def test_unknown_format_raises_error(self):
        with self.assertRaises(ValueError):
            build_report(make_workouts(), 80, "pdf")

    def test_unknown_activity_raises_error(self):
        workouts = make_workouts()
        workouts[0].activity_type = ActivityType(name="Yoga")
        with self.assertRaises(ValueError):
            build_report(workouts, 80, "text")
