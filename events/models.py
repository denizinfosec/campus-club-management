from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.core.validators import MinValueValidator

User = get_user_model()


class Event(models.Model):
    """Event model for club events."""
    
    title = models.CharField(
        max_length=255,
        help_text='Event title'
    )
    
    description = models.TextField(
        help_text='Event description'
    )
    
    club = models.ForeignKey(
        'clubs.Club',
        on_delete=models.CASCADE,
        help_text='Club hosting the event'
    )
    
    date = models.DateTimeField(
        help_text='Event date and time'
    )
    
    location = models.CharField(
        max_length=255,
        help_text='Event location'
    )
    
    max_participants = models.IntegerField(
        validators=[MinValueValidator(1)],
        help_text='Maximum number of participants'
    )
    
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_events',
        help_text='User who created the event'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['date']
        verbose_name = 'Event'
        verbose_name_plural = 'Events'
    
    def __str__(self):
        return f"{self.title} - {self.date.strftime('%Y-%m-%d %H:%M')}"
    
    def participant_count(self):
        """Return number of participants registered."""
        return self.eventregistration_set.count()
    
    def is_full(self):
        """Check if event is at capacity."""
        return self.participant_count() >= self.max_participants
    
    def is_upcoming(self):
        """Check if event is in the future."""
        return self.date > timezone.now()
    
    def remaining_spots(self):
        """Return number of remaining spots."""
        return max(0, self.max_participants - self.participant_count())


class EventRegistration(models.Model):
    """Model to track user registration for events."""
    
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        help_text='Event being registered for'
    )
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='event_registrations',
        help_text='User registered for the event'
    )
    
    registered_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('event', 'user')  # Prevent duplicate registrations
        ordering = ['-registered_at']
        verbose_name = 'Event Registration'
        verbose_name_plural = 'Event Registrations'
    
    def __str__(self):
        return f"{self.user.username} - {self.event.title}"
