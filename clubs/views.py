from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_http_methods
from .models import Club
from .forms import ClubForm


@require_http_methods(["GET"])
def club_list(request):
    """Display list of approved clubs."""
    # Only show approved clubs to students
    if request.user.is_authenticated and request.user.is_admin_user():
        clubs = Club.objects.all()
    else:
        clubs = Club.objects.filter(is_approved=True)
    
    context = {
        'clubs': clubs,
        'page_title': 'Clubs'
    }
    return render(request, 'clubs/club_list.html', context)


@require_http_methods(["GET"])
def club_detail(request, club_id):
    """Display club details."""
    club = get_object_or_404(Club, id=club_id)
    
    # Check if user can view this club
    if not club.is_approved and (not request.user.is_authenticated or not request.user.is_admin_user()):
        if not (request.user.is_authenticated and club.is_manager(request.user)):
            return HttpResponseForbidden("This club is not yet approved.")
    
    is_member = False
    if request.user.is_authenticated:
        is_member = club.members.filter(id=request.user.id).exists()
    
    events = club.event_set.all()
    
    context = {
        'club': club,
        'is_member': is_member,
        'events': events,
        'page_title': club.name
    }
    return render(request, 'clubs/club_detail.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def create_club(request):
    """Create a new club (club manager only)."""
    if not request.user.is_club_manager() and not request.user.is_admin_user():
        messages.error(request, 'You do not have permission to create clubs.')
        return HttpResponseForbidden("You do not have permission to create clubs.")
    
    if request.method == 'POST':
        form = ClubForm(request.POST, request.FILES)
        if form.is_valid():
            club = form.save(commit=False)
            club.manager = request.user
            club.save()
            club.members.add(request.user)  # Manager is automatically a member
            messages.success(request, 'Club created successfully! Admin must approve it.')
            return redirect('clubs:club_detail', club_id=club.id)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = ClubForm()
    
    return render(request, 'clubs/create_club.html', {'form': form})


@login_required
@require_http_methods(["GET", "POST"])
def edit_club(request, club_id):
    """Edit a club (manager only)."""
    club = get_object_or_404(Club, id=club_id)
    
    if club.manager != request.user and not request.user.is_admin_user():
        return HttpResponseForbidden("You do not have permission to edit this club.")
    
    if request.method == 'POST':
        form = ClubForm(request.POST, request.FILES, instance=club)
        if form.is_valid():
            form.save()
            messages.success(request, 'Club updated successfully!')
            return redirect('clubs:club_detail', club_id=club.id)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = ClubForm(instance=club)
    
    return render(request, 'clubs/edit_club.html', {'form': form, 'club': club})


@login_required
@require_http_methods(["POST"])
def join_club(request, club_id):
    """Join a club."""
    club = get_object_or_404(Club, id=club_id)
    
    if not club.is_approved:
        messages.error(request, 'This club is not yet approved.')
        return redirect('clubs:club_detail', club_id=club.id)
    
    if request.user in club.members.all():
        messages.info(request, 'You are already a member of this club.')
    else:
        club.members.add(request.user)
        messages.success(request, f'You have joined {club.name}!')
    
    return redirect('clubs:club_detail', club_id=club.id)


@login_required
@require_http_methods(["POST"])
def leave_club(request, club_id):
    """Leave a club."""
    club = get_object_or_404(Club, id=club_id)
    
    if request.user not in club.members.all():
        messages.info(request, 'You are not a member of this club.')
    else:
        club.members.remove(request.user)
        messages.success(request, f'You have left {club.name}.')
    
    return redirect('clubs:club_detail', club_id=club.id)


@login_required
@require_http_methods(["GET"])
def manager_dashboard(request):
    """Club manager dashboard."""
    if not request.user.is_club_manager() and not request.user.is_admin_user():
        return HttpResponseForbidden("Access denied.")
    
    managed_clubs = Club.objects.filter(manager=request.user)
    
    context = {
        'managed_clubs': managed_clubs,
        'page_title': 'Club Manager Dashboard'
    }
    return render(request, 'clubs/manager_dashboard.html', context)


@login_required
@require_http_methods(["GET"])
def club_members(request, club_id):
    """View club members (manager only)."""
    club = get_object_or_404(Club, id=club_id)
    
    if club.manager != request.user and not request.user.is_admin_user():
        return HttpResponseForbidden("You do not have permission to view club members.")
    
    members = club.members.all()
    
    context = {
        'club': club,
        'members': members,
        'page_title': f'{club.name} Members'
    }
    return render(request, 'clubs/club_members.html', context)
