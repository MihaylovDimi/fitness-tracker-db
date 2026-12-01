from django.db import models


class WorkoutLog(models.Model):
    """One logged workout in the FitnessTracker."""

    activity_date = models.DateField()
    distance_km = models.DecimalField(max_digits=5, decimal_places=2)
    calories = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.activity_date}: {self.distance_km} km"
