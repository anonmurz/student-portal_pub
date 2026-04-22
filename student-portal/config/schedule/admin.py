from django.contrib import admin
from .models import Lesson

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('subject', 'day_of_week', 'start_time', 'end_time', 'room', 'week_type')
    list_filter = ('day_of_week', 'week_type', 'subject')
    list_editable = ('room',)  # быстрое редактирование аудитории