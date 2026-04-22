from django.contrib import admin
from .models import Subject, Homework, NotificationSettings

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'teacher')
    search_fields = ('name',)

@admin.register(Homework)
class HomeworkAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'subject', 'due_date', 'is_completed')
    list_filter = ('is_completed', 'subject', 'due_date')
    search_fields = ('title', 'user__username')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(NotificationSettings)
class NotificationSettingsAdmin(admin.ModelAdmin):
    list_display = ('user', 'notify_before_days', 'email_notifications')