from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Lesson

@login_required
def weekly_schedule(request):
    days = [
        (0, 'Понедельник'),
        (1, 'Вторник'),
        (2, 'Среда'),
        (3, 'Четверг'),
        (4, 'Пятница'),
        (5, 'Суббота'),
        (6, 'Воскресенье'),
    ]
    # Получаем все занятия, сгруппированные по дню недели
    lessons_by_day = {}
    for day_code, day_name in days:
        lessons_by_day[day_code] = {
            'name': day_name,
            'lessons': Lesson.objects.filter(day_of_week=day_code).select_related('subject').order_by('start_time')
        }
    context = {'schedule': lessons_by_day}
    return render(request, 'schedule/weekly.html', context)