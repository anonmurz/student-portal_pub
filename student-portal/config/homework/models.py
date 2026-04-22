from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Subject(models.Model):
    """Учебный предмет (дисциплина)"""
    name = models.CharField(max_length=200, verbose_name="Название")
    teacher = models.CharField(max_length=200, blank=True, verbose_name="Преподаватель")

    class Meta:
        verbose_name = "Предмет"
        verbose_name_plural = "Предметы"
        ordering = ['name']

    def __str__(self):
        return self.name


class Homework(models.Model):
    """Домашнее задание, создаваемое студентом"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='homeworks', verbose_name="Студент")
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Предмет")
    title = models.CharField(max_length=200, verbose_name="Название задания")
    description = models.TextField(blank=True, verbose_name="Описание")
    due_date = models.DateTimeField(verbose_name="Срок сдачи")
    is_completed = models.BooleanField(default=False, verbose_name="Выполнено")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Создано")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Обновлено")

    class Meta:
        verbose_name = "Домашнее задание"
        verbose_name_plural = "Домашние задания"
        ordering = ['due_date', '-created_at']

    def __str__(self):
        return f"{self.title} ({self.user.username})"

    def is_overdue(self):
        """Просрочено ли задание (не выполнено и срок прошёл)"""
        return not self.is_completed and self.due_date < timezone.now()


class NotificationSettings(models.Model):
    """Индивидуальные настройки уведомлений для пользователя"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='notification_settings', verbose_name="Пользователь")
    notify_before_days = models.PositiveSmallIntegerField(default=1, verbose_name="Напоминать за N дней до дедлайна")
    email_notifications = models.BooleanField(default=True, verbose_name="Email-уведомления")
    telegram_notifications = models.BooleanField(default=False, verbose_name="Telegram (заглушка)")

    class Meta:
        verbose_name = "Настройки уведомлений"
        verbose_name_plural = "Настройки уведомлений"

    def __str__(self):
        return f"Настройки для {self.user.username}"