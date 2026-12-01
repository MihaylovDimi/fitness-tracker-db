from django.db import models


class ActivityType(models.Model):
    """A type of activity, such as Running, Cycling or Swimming."""

    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class WorkoutLog(models.Model):
    """One logged workout in the FitnessTracker."""

    activity_date = models.DateField(db_index=True)
    distance_km = models.DecimalField(max_digits=5, decimal_places=2)
    calories = models.PositiveIntegerField(null=True, blank=True)
    activity_type = models.ForeignKey(
        ActivityType, null=True, blank=True, on_delete=models.PROTECT
    )

    def __str__(self):
        return f"{self.activity_date}: {self.distance_km} km"
