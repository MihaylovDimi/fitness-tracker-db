from django.contrib import admin

from .models import ActivityType, WorkoutLog

admin.site.register(ActivityType)
admin.site.register(WorkoutLog)
