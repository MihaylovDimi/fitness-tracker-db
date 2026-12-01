"""Unit tests for the FitnessTracker models."""
from datetime import date
from decimal import Decimal

from django.db import IntegrityError
from django.test import TestCase

from .models import ActivityType, WorkoutLog


class WorkoutLogTests(TestCase):
    """Tests for logging workouts and activity types."""

    def setUp(self):
        self.running = ActivityType.objects.create(name="Running")

    def test_logged_run_is_saved(self):
        WorkoutLog.objects.create(
            activity_date=date(2026, 12, 1),
            distance_km=Decimal("5.00"),
            activity_type=self.running,
        )
        self.assertEqual(WorkoutLog.objects.count(), 1)

    def test_calories_are_optional(self):
        workout = WorkoutLog.objects.create(
            activity_date=date(2026, 12, 1),
            distance_km=Decimal("10.00"),
        )
        self.assertIsNone(workout.calories)

    def test_workout_is_shown_as_readable_text(self):
        workout = WorkoutLog(
            activity_date=date(2026, 12, 1),
            distance_km=Decimal("42.20"),
        )
        self.assertEqual(str(workout), "2026-12-01: 42.20 km")

    def test_activity_type_name_must_be_unique(self):
        with self.assertRaises(IntegrityError):
            ActivityType.objects.create(name="Running")
