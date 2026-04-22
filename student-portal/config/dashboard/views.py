from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils import timezone
import datetime
from schedule.models import Lesson
from homework.models import Homework

@login_required
def dashboard(request):
    user = request.user
    now = timezone.now()
    today = now.date()
    weekday = today.weekday()  # 0-Пн ... 6-Вс

    # 1. Сегодняшние пары
    today_lessons = Lesson.objects.filter(day_of_week=weekday).select_related('subject').order_by('start_time')

    # 2. Ближайшие дедлайны (не выполненные, с датой >= сейчас)
    upcoming_deadlines = Homework.objects.filter(
        user=user,
        is_completed=False,
        due_date__gte=now
    ).select_related('subject').order_by('due_date')[:5]

    # 3. Все активные ДЗ (для колонки "Моё ДЗ")
    my_homeworks = Homework.objects.filter(
        user=user,
        is_completed=False
    ).select_related('subject').order_by('due_date')

    context = {
        'today_lessons': today_lessons,
        'upcoming_deadlines': upcoming_deadlines,
        'my_homeworks': my_homeworks,
        'today': today,
    }
    return render(request, 'dashboard/dashboard.html', context)