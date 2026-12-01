"""Data migration: copy text categories into the ActivityType table."""
from django.db import migrations


def copy_categories(apps, schema_editor):
    """Create an ActivityType for each category and link the workout."""
    ActivityType = apps.get_model("fitness_app", "ActivityType")
    WorkoutLog = apps.get_model("fitness_app", "WorkoutLog")
    for workout in WorkoutLog.objects.all():
        activity_type, _ = ActivityType.objects.get_or_create(
            name=workout.category
        )
        workout.activity_type = activity_type
        workout.save(update_fields=["activity_type"])


def restore_categories(apps, schema_editor):
    """Reverse step: copy the type names back into the text field."""
    WorkoutLog = apps.get_model("fitness_app", "WorkoutLog")
    for workout in WorkoutLog.objects.exclude(activity_type=None):
        workout.category = workout.activity_type.name
        workout.save(update_fields=["category"])


class Migration(migrations.Migration):

    dependencies = [
        ("fitness_app", "0004_activitytype_table"),
    ]

    operations = [
        migrations.RunPython(copy_categories, restore_categories),
    ]
