from django.urls import path
from . import views

app_name = 'student'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('events/', views.events, name='events'),
    path('clubs/', views.clubs, name='clubs'),
    path('announcements/', views.announcements, name='announcements'),
    path('resources/', views.resources, name='resources'),
    path('collaborations/', views.collaborations, name='collaborations'),
]