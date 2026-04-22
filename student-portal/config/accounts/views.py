from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from homework.models import NotificationSettings
from .forms import NotificationSettingsForm

# Для входа используем стандартный LoginView, но можно и свою функцию
from django.contrib.auth.views import LoginView, LogoutView

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

@login_required
def profile_view(request):
    # Получаем или создаём настройки уведомлений
    settings, created = NotificationSettings.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = NotificationSettingsForm(request.POST, instance=settings)
        if form.is_valid():
            form.save()
            messages.success(request, 'Настройки сохранены')
            return redirect('profile')
    else:
        form = NotificationSettingsForm(instance=settings)
    return render(request, 'accounts/profile.html', {'form': form})