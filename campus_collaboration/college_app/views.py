from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import Event, Club, Announcement, Resource, Collaboration
from .forms import EventForm, ClubForm, AnnouncementForm, ResourceForm, CollaborationForm

@staff_member_required
def dashboard(request):
    context = {
        'events_count': Event.objects.count(),
        'clubs_count': Club.objects.count(),
        'announcements_count': Announcement.objects.count(),
        'resources_count': Resource.objects.count(),
        'collaborations_count': Collaboration.objects.count(),
        'recent_events': Event.objects.all()[:5],
        'recent_announcements': Announcement.objects.all()[:5],
    }
    return render(request, 'college_app/dashboard.html', context)

# Event Views
@staff_member_required
def event_list(request):
    events = Event.objects.all()
    return render(request, 'college_app/event_list.html', {'events': events})

@staff_member_required
def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event created successfully!')
            return redirect('college:event_list')
    else:
        form = EventForm()
    return render(request, 'college_app/event_form.html', {'form': form, 'title': 'Create Event'})

@staff_member_required
def event_edit(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event updated successfully!')
            return redirect('college:event_list')
    else:
        form = EventForm(instance=event)
    return render(request, 'college_app/event_form.html', {'form': form, 'title': 'Edit Event'})

@staff_member_required
def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Event deleted successfully!')
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

# Club Views
@staff_member_required
def club_list(request):
    clubs = Club.objects.all()
    return render(request, 'college_app/club_list.html', {'clubs': clubs})

@staff_member_required
def club_create(request):
    if request.method == 'POST':
        form = ClubForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Club created successfully!')
            return redirect('college:club_list')
    else:
        form = ClubForm()
    return render(request, 'college_app/club_form.html', {'form': form, 'title': 'Create Club'})

@staff_member_required
def club_edit(request, pk):
    club = get_object_or_404(Club, pk=pk)
    if request.method == 'POST':
        form = ClubForm(request.POST, request.FILES, instance=club)
        if form.is_valid():
            form.save()
            messages.success(request, 'Club updated successfully!')
            return redirect('college:club_list')
    else:
        form = ClubForm(instance=club)
    return render(request, 'college_app/club_form.html', {'form': form, 'title': 'Edit Club'})

@staff_member_required
def club_delete(request, pk):
    club = get_object_or_404(Club, pk=pk)
    if request.method == 'POST':
        club.delete()
        messages.success(request, 'Club deleted successfully!')
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

# Announcement Views
@staff_member_required
def announcement_list(request):
    announcements = Announcement.objects.all()
    return render(request, 'college_app/announcement_list.html', {'announcements': announcements})

@staff_member_required
def announcement_create(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            announcement = form.save(commit=False)
            announcement.created_by = request.user
            announcement.save()
            messages.success(request, 'Announcement created successfully!')
            return redirect('college:announcement_list')
    else:
        form = AnnouncementForm()
    return render(request, 'college_app/announcement_form.html', {'form': form, 'title': 'Create Announcement'})

@staff_member_required
def announcement_edit(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)
    if request.method == 'POST':
        form = AnnouncementForm(request.POST, instance=announcement)
        if form.is_valid():
            form.save()
            messages.success(request, 'Announcement updated successfully!')
            return redirect('college:announcement_list')
    else:
        form = AnnouncementForm(instance=announcement)
    return render(request, 'college_app/announcement_form.html', {'form': form, 'title': 'Edit Announcement'})

@staff_member_required
def announcement_delete(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)
    if request.method == 'POST':
        announcement.delete()
        messages.success(request, 'Announcement deleted successfully!')
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

# Resource Views
@staff_member_required
def resource_list(request):
    resources = Resource.objects.all()
    return render(request, 'college_app/resource_list.html', {'resources': resources})

@staff_member_required
def resource_create(request):
    if request.method == 'POST':
        form = ResourceForm(request.POST, request.FILES)
        if form.is_valid():
            resource = form.save(commit=False)
            resource.uploaded_by = request.user
            resource.save()
            messages.success(request, 'Resource uploaded successfully!')
            return redirect('college:resource_list')
    else:
        form = ResourceForm()
    return render(request, 'college_app/resource_form.html', {'form': form, 'title': 'Upload Resource'})

@staff_member_required
def resource_edit(request, pk):
    resource = get_object_or_404(Resource, pk=pk)
    if request.method == 'POST':
        form = ResourceForm(request.POST, request.FILES, instance=resource)
        if form.is_valid():
            form.save()
            messages.success(request, 'Resource updated successfully!')
            return redirect('college:resource_list')
    else:
        form = ResourceForm(instance=resource)
    return render(request, 'college_app/resource_form.html', {'form': form, 'title': 'Edit Resource'})

@staff_member_required
def resource_delete(request, pk):
    resource = get_object_or_404(Resource, pk=pk)
    if request.method == 'POST':
        resource.delete()
        messages.success(request, 'Resource deleted successfully!')
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

# Collaboration Views
@staff_member_required
def collaboration_list(request):
    collaborations = Collaboration.objects.all()
    return render(request, 'college_app/collaboration_list.html', {'collaborations': collaborations})

@staff_member_required
def collaboration_create(request):
    if request.method == 'POST':
        form = CollaborationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Collaboration opportunity created successfully!')
            return redirect('college:collaboration_list')
    else:
        form = CollaborationForm()
    return render(request, 'college_app/collaboration_form.html', {'form': form, 'title': 'Create Collaboration'})

@staff_member_required
def collaboration_edit(request, pk):
    collaboration = get_object_or_404(Collaboration, pk=pk)
    if request.method == 'POST':
        form = CollaborationForm(request.POST, instance=collaboration)
        if form.is_valid():
            form.save()
            messages.success(request, 'Collaboration updated successfully!')
            return redirect('college:collaboration_list')
    else:
        form = CollaborationForm(instance=collaboration)
    return render(request, 'college_app/collaboration_form.html', {'form': form, 'title': 'Edit Collaboration'})

@staff_member_required
def collaboration_delete(request, pk):
    collaboration = get_object_or_404(Collaboration, pk=pk)
    if request.method == 'POST':
        collaboration.delete()
        messages.success(request, 'Collaboration deleted successfully!')
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

# Add these methods to your college_app/views.py

from django.http import JsonResponse
import json

@staff_member_required
def event_get(request, pk):
    event = get_object_or_404(Event, pk=pk)
    data = {
        'success': True,
        'event': {
            'id': event.id,
            'title': event.title,
            'description': event.description,
            'date': event.date.strftime('%Y-%m-%dT%H:%M'),
            'location': event.location,
            'organizer': event.organizer,
            'image': event.image.url if event.image else None,
        }
    }
    return JsonResponse(data)

@staff_member_required
def event_count(request):
    return JsonResponse({'count': Event.objects.count()})
@staff_member_required
def club_count(request):
    return JsonResponse({'count': Club.objects.count()})
@staff_member_required
def announcement_count(request):
    return JsonResponse({'count': Announcement.objects.count()})
@staff_member_required
def resource_count(request):
    return JsonResponse({'count': Resource.objects.count()})
@staff_member_required
def collaboration_count(request):
    return JsonResponse({'count': Collaboration.objects.count()})

@staff_member_required
def club_get(request, pk):
    club = get_object_or_404(Club, pk=pk)
    data = {
        'success': True,
        'club': {
            'id': club.id,
            'name': club.name,
            'description': club.description,
            'category': club.category,
            'coordinator': club.coordinator,
            'email': club.email,
            'established_date': club.established_date.strftime('%Y-%m-%d'),
            'logo': club.logo.url if club.logo else None,
        }
    }
    return JsonResponse(data)

@staff_member_required
def announcement_get(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)
    data = {
        'success': True,
        'announcement': {
            'id': announcement.id,
            'title': announcement.title,
            'content': announcement.content,
            'priority': announcement.priority,
            'expires_at': announcement.expires_at.strftime('%Y-%m-%dT%H:%M') if announcement.expires_at else None,
        }
    }
    return JsonResponse(data)

@staff_member_required
def resource_get(request, pk):
    resource = get_object_or_404(Resource, pk=pk)
    data = {
        'success': True,
        'resource': {
            'id': resource.id,
            'title': resource.title,
            'description': resource.description,
            'resource_type': resource.resource_type,
            'file': resource.file.url if resource.file else None,
            'file_name': resource.file.name.split('/')[-1] if resource.file else None,
        }
    }
    return JsonResponse(data)

@staff_member_required
def collaboration_get(request, pk):
    collaboration = get_object_or_404(Collaboration, pk=pk)
    data = {
        'success': True,
        'collaboration': {
            'id': collaboration.id,
            'title': collaboration.title,
            'description': collaboration.description,
            'department': collaboration.department,
            'contact_person': collaboration.contact_person,
            'contact_email': collaboration.contact_email,
            'status': collaboration.status,
        }
    }
    return JsonResponse(data)