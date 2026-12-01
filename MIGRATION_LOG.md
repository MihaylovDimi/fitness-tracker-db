# Migration Log: FitnessTracker

| Migration | Change | Type |
|-----------|--------|------|
| 0001_initial | Create the WorkoutLog table (id, activity_date, distance_km) | Baseline |
| 0002_workoutlog_calories | Add a calories field that allows null values | Non-breaking |
| 0003_workoutlog_category | Add a text category field with the default "Running" | Non-breaking |
| 0004_activitytype_table | Create the ActivityType table and a nullable activity_type link on WorkoutLog | Non-breaking |
| 0005_copy_categories | Data migration: copy each text category into ActivityType and link the workout | Data migration (reversible) |
| 0006_remove_category_text | Remove the old text category field | Breaking |

## Rollback test

- Rolled back with `python manage.py migrate fitness_app 0001`.
  The calories column was removed and the two existing workout
  records (5 km and 10 km) remained in the table.
- Migrated forward again with `python manage.py migrate fitness_app`.
  The calories column was restored and the records were unchanged.

## Handling the breaking change

Deleting the category column on its own would have lost the activity
type of every existing workout. The change was split into three steps:

1. 0004 added the new table and link without removing anything.
2. 0005 copied the existing categories (Running, Cycling, Swimming)
   into ActivityType and linked each workout to its type.
3. 0006 removed the old column only after the data was copied.

After migrating, all three workouts kept their activity type, so no
data was lost. Migration 0005 also has a reverse function, so the
whole change can be rolled back.

## Technical spike: indexing (optional task)

| Migration | Change | Type |
|-----------|--------|------|
| 0007_index_activity_date | Add a database index on activity_date for faster run history retrieval | Non-breaking |

The older migrations were reviewed but not squashed. Each one is small
and records one step of the schema history, and rewriting migrations
that have already been applied would add risk without real benefit.
