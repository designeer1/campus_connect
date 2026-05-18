from django.urls import path
from . import views

app_name = 'college'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    
    # Events
    path('events/', views.event_list, name='event_list'),
    path('events/create/', views.event_create, name='event_create'),
    path('events/<int:pk>/edit/', views.event_edit, name='event_edit'),
    path('events/<int:pk>/delete/', views.event_delete, name='event_delete'),
    
    # Clubs
    path('clubs/', views.club_list, name='club_list'),
    path('clubs/create/', views.club_create, name='club_create'),
    path('clubs/<int:pk>/edit/', views.club_edit, name='club_edit'),
    path('clubs/<int:pk>/delete/', views.club_delete, name='club_delete'),
    
    # Announcements
    path('announcements/', views.announcement_list, name='announcement_list'),
    path('announcements/create/', views.announcement_create, name='announcement_create'),
    path('announcements/<int:pk>/edit/', views.announcement_edit, name='announcement_edit'),
    path('announcements/<int:pk>/delete/', views.announcement_delete, name='announcement_delete'),
    
    # Resources
    path('resources/', views.resource_list, name='resource_list'),
    path('resources/create/', views.resource_create, name='resource_create'),
    path('resources/<int:pk>/edit/', views.resource_edit, name='resource_edit'),
    path('resources/<int:pk>/delete/', views.resource_delete, name='resource_delete'),
    
    # Collaborations
    path('collaborations/', views.collaboration_list, name='collaboration_list'),
    path('collaborations/create/', views.collaboration_create, name='collaboration_create'),
    path('collaborations/<int:pk>/edit/', views.collaboration_edit, name='collaboration_edit'),
    path('collaborations/<int:pk>/delete/', views.collaboration_delete, name='collaboration_delete'),

    # Add these to your urlpatterns

# AJAX endpoints for events
path('events/<int:pk>/get/', views.event_get, name='event_get'),
path('events/count/', views.event_count, name='event_count'),

# AJAX endpoints for clubs
path('clubs/<int:pk>/get/', views.club_get, name='club_get'),
path('clubs/count/', views.club_count, name='club_count'),

# AJAX endpoints for announcements
path('announcements/<int:pk>/get/', views.announcement_get, name='announcement_get'),
path('announcements/count/', views.announcement_count, name='announcement_count'),

# AJAX endpoints for resources
path('resources/<int:pk>/get/', views.resource_get, name='resource_get'),
path('resources/count/', views.resource_count, name='resource_count'),

# AJAX endpoints for collaborations
path('collaborations/<int:pk>/get/', views.collaboration_get, name='collaboration_get'),
path('collaborations/count/', views.collaboration_count, name='collaboration_count'),
]