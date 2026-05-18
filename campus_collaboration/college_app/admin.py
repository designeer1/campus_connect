from django.contrib import admin
from .models import Event, Club, Announcement, Resource, Collaboration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'date', 'location', 'organizer']
    list_filter = ['date']
    search_fields = ['title', 'description']

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'coordinator', 'email']
    list_filter = ['category']
    search_fields = ['name', 'description']

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'created_by', 'created_at']
    list_filter = ['priority', 'created_at']
    search_fields = ['title', 'content']

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'resource_type', 'uploaded_by', 'uploaded_at']
    list_filter = ['resource_type', 'uploaded_at']
    search_fields = ['title', 'description']

@admin.register(Collaboration)
class CollaborationAdmin(admin.ModelAdmin):
    list_display = ['title', 'department', 'contact_person', 'status']
    list_filter = ['department', 'status']
    search_fields = ['title', 'description']