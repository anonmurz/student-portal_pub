from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.http import require_POST
from django.utils import timezone
from django.contrib import messages
import json
from .models import Homework, Subject
from .forms import HomeworkForm

@login_required
def homework_list(request):
    """Страница со списком всех заданий пользователя"""
    homeworks = Homework.objects.filter(user=request.user).select_related('subject')
    # Разделим на активные и завершённые для удобства
    active = homeworks.filter(is_completed=False)
    completed = homeworks.filter(is_completed=True)
    return render(request, 'homework/list.html', {
        'active_homeworks': active,
        'completed_homeworks': completed,
    })

@login_required
def homework_create(request):
    """Создание нового задания"""
    if request.method == 'POST':
        form = HomeworkForm(request.POST)
        if form.is_valid():
            homework = form.save(commit=False)
            homework.user = request.user
            homework.save()
            messages.success(request, 'Задание добавлено!')
            return redirect('homework_list')
    else:
        form = HomeworkForm()
    return render(request, 'homework/form.html', {'form': form, 'action': 'Создать'})

@login_required
def homework_edit(request, pk):
    """Редактирование существующего задания"""
    homework = get_object_or_404(Homework, pk=pk, user=request.user)
    if request.method == 'POST':
        form = HomeworkForm(request.POST, instance=homework)
        if form.is_valid():
            form.save()
            messages.success(request, 'Задание обновлено')
            return redirect('homework_list')
    else:
        form = HomeworkForm(instance=homework)
    return render(request, 'homework/form.html', {'form': form, 'action': 'Редактировать'})

@login_required
def homework_delete(request, pk):
    """Удаление задания (с подтверждением)"""
    homework = get_object_or_404(Homework, pk=pk, user=request.user)
    if request.method == 'POST':
        homework.delete()
        messages.success(request, 'Задание удалено')
        return redirect('homework_list')
    return render(request, 'homework/confirm_delete.html', {'homework': homework})

@login_required
@require_POST
def toggle_homework(request, pk):
    """AJAX-эндпоинт для отметки выполнения"""
    homework = get_object_or_404(Homework, pk=pk, user=request.user)
    try:
        data = json.loads(request.body)
        completed = data.get('completed', False)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    homework.is_completed = completed
    homework.save()
    return JsonResponse({'status': 'ok', 'is_completed': homework.is_completed})