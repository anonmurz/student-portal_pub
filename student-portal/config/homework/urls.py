from django.urls import path
from . import views

urlpatterns = [
    path('', views.homework_list, name='homework_list'),
    path('create/', views.homework_create, name='homework_create'),
    path('<int:pk>/edit/', views.homework_edit, name='homework_edit'),
    path('<int:pk>/delete/', views.homework_delete, name='homework_delete'),
    path('<int:pk>/toggle/', views.toggle_homework, name='homework_toggle'),
]