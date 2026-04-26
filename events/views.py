from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from django.db.models import Count
from .models import Event, EventRegistration
from .forms import EventForm


@require_http_methods(["GET"])
def event_list(request):
    """Display list of events."""
    events = Event.objects.filter(date__gte=timezone.now()).order_by('date')
    
    context = {
        'events': events,
        'page_title': 'Upcoming Events'
    }
    return render(request, 'events/event_list.html', context)


@require_http_methods(["GET"])
def event_detail(request, event_id):
    """Display event details."""
    event = get_object_or_404(Event, id=event_id)
    
    is_registered = False
    if request.user.is_authenticated:
        is_registered = EventRegistration.objects.filter(
            event=event,
            user=request.user
        ).exists()
    
    participants = event.eventregistration_set.select_related('user')
    
    context = {
        'event': event,
        'is_registered': is_registered,
        'participants': participants,
        'page_title': event.title
    }
    return render(request, 'events/event_detail.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def create_event(request):
    """Create a new event (club manager only)."""
    if not request.user.is_club_manager() and not request.user.is_admin_user():
        messages.error(request, 'You do not have permission to create events.')
        return HttpResponseForbidden("You do not have permission to create events.")
    
    # Get clubs managed by user
    managed_clubs = request.user.managed_clubs.all()
    
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.created_by = request.user
            event.save()
            messages.success(request, 'Event created successfully!')
            return redirect('events:detail', event_id=event.id)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = EventForm()
        form.fields['club'].queryset = managed_clubs
    
    context = {
        'form': form,
        'page_title': 'Create Event'
    }
    return render(request, 'events/create_event.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def edit_event(request, event_id):
    """Edit an event (creator/manager only)."""
    event = get_object_or_404(Event, id=event_id)
    
    if event.created_by != request.user and not request.user.is_admin_user():
        return HttpResponseForbidden("You do not have permission to edit this event.")
    
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event updated successfully!')
            return redirect('events:detail', event_id=event.id)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = EventForm(instance=event)
    
    context = {
        'form': form,
        'event': event,
        'page_title': f'Edit: {event.title}'
    }
    return render(request, 'events/edit_event.html', context)


@login_required
@require_http_methods(["POST"])
def delete_event(request, event_id):
    """Delete an event (creator/admin only)."""
    event = get_object_or_404(Event, id=event_id)
    
    if event.created_by != request.user and not request.user.is_admin_user():
        return HttpResponseForbidden("You do not have permission to delete this event.")
    
    club_id = event.club.id
    event.delete()
    messages.success(request, 'Event deleted successfully!')
    return redirect('clubs:detail', club_id=club_id)


@login_required
@require_http_methods(["POST"])
def register_event(request, event_id):
    """Register a user for an event."""
    event = get_object_or_404(Event, id=event_id)
    
    # Check if event is full
    if event.is_full():
        messages.error(request, 'This event is at capacity.')
        return redirect('events:detail', event_id=event.id)
    
    # Check for existing registration
    if EventRegistration.objects.filter(event=event, user=request.user).exists():
        messages.info(request, 'You are already registered for this event.')
        return redirect('events:detail', event_id=event.id)
    
    # Register user
    EventRegistration.objects.create(event=event, user=request.user)
    messages.success(request, f'You have registered for {event.title}!')
    return redirect('events:detail', event_id=event.id)


@login_required
@require_http_methods(["POST"])
def cancel_registration(request, event_id):
    """Cancel event registration."""
    event = get_object_or_404(Event, id=event_id)
    
    registration = get_object_or_404(
        EventRegistration,
        event=event,
        user=request.user
    )
    
    registration.delete()
    messages.success(request, f'You have cancelled registration for {event.title}.')
    return redirect('events:detail', event_id=event.id)


@login_required
@require_http_methods(["GET"])
def event_participants(request, event_id):
    """View event participants (organizer only)."""
    event = get_object_or_404(Event, id=event_id)
    
    if event.created_by != request.user and not request.user.is_admin_user():
        return HttpResponseForbidden("You do not have permission to view participants.")
    
    participants = event.eventregistration_set.select_related('user').order_by('-registered_at')
    
    context = {
        'event': event,
        'participants': participants,
        'page_title': f'{event.title} - Participants'
    }
    return render(request, 'events/event_participants.html', context)
