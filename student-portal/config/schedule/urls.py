from django.urls import path
from . import views

urlpatterns = [
    path('', views.weekly_schedule, name='weekly_schedule'),
]