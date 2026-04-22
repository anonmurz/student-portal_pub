from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('homework/', include('homework.urls')),
    path('schedule/', include('schedule.urls')),
    # Редирект с корня на дашборд (если пользователь залогинен, иначе на логин)
    path('', lambda request: redirect('dashboard')),
]