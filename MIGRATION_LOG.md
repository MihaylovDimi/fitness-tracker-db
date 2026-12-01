# Migration Log: FitnessTracker

| Migration | Change | Type |
|-----------|--------|------|
| 0001_initial | Create the WorkoutLog table (id, activity_date, distance_km) | Baseline |
| 0002_workoutlog_calories | Add a calories field that allows null values | Non-breaking |

## Rollback test

- Rolled back with `python manage.py migrate fitness_app 0001`.
  The calories column was removed and the two existing workout
  records (5 km and 10 km) remained in the table.
- Migrated forward again with `python manage.py migrate fitness_app`.
  The calories column was restored and the records were unchanged.
