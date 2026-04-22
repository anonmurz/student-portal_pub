from django.db import models
from homework.models import Subject

class Lesson(models.Model):
    """Одно занятие в расписании"""
    DAY_CHOICES = [
        (0, 'Понедельник'),
        (1, 'Вторник'),
        (2, 'Среда'),
        (3, 'Четверг'),
        (4, 'Пятница'),
        (5, 'Суббота'),
        (6, 'Воскресенье'),
    ]
    WEEK_TYPE_CHOICES = [
        ('both', 'Каждую неделю'),
        ('numerator', 'Числитель'),
        ('denominator', 'Знаменатель'),
    ]

    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='lessons', verbose_name="Предмет")
    day_of_week = models.IntegerField(choices=DAY_CHOICES, verbose_name="День недели")
    start_time = models.TimeField(verbose_name="Время начала")
    end_time = models.TimeField(verbose_name="Время окончания")
    room = models.CharField(max_length=20, blank=True, verbose_name="Аудитория")
    week_type = models.CharField(max_length=15, choices=WEEK_TYPE_CHOICES, default='both', verbose_name="Тип недели")
    group = models.CharField(max_length=50, blank=True, verbose_name="Группа")  # если нужно разделение по группам

    class Meta:
        verbose_name = "Занятие"
        verbose_name_plural = "Расписание"
        ordering = ['day_of_week', 'start_time']

    def __str__(self):
        return f"{self.subject.name} ({self.get_day_of_week_display()} {self.start_time})"