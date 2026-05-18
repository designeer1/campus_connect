from django.shortcuts import render
from college_app.models import Event, Club, Announcement, Resource, Collaboration

def dashboard(request):
    events = Event.objects.all().order_by('-date')[:6]
    clubs = Club.objects.all()[:6]
    announcements = Announcement.objects.all().order_by('-created_at')[:5]
    resources = Resource.objects.all().order_by('-uploaded_at')[:6]
    collaborations = Collaboration.objects.filter(status='active')[:4]
    
    context = {
        'events': events,
        'clubs': clubs,
        'announcements': announcements,
        'resources': resources,
        'collaborations': collaborations,
    }
    return render(request, 'student_app/dashboard.html', context)

def events(request):
    events = Event.objects.all().order_by('-date')
    return render(request, 'student_app/events.html', {'events': events})

def clubs(request):
    clubs = Club.objects.all().order_by('name')
    return render(request, 'student_app/clubs.html', {'clubs': clubs})

def announcements(request):
    announcements = Announcement.objects.all().order_by('-created_at')
    return render(request, 'student_app/announcements.html', {'announcements': announcements})

def resources(request):
    resources = Resource.objects.all().order_by('-uploaded_at')
    return render(request, 'student_app/resources.html', {'resources': resources})

def collaborations(request):
    collaborations = Collaboration.objects.filter(status='active').order_by('-created_at')
    return render(request, 'student_app/collaborations.html', {'collaborations': collaborations})