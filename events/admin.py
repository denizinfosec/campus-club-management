from django.contrib import admin
from .models import Event, EventRegistration


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    """Event admin."""
    list_display = ['title', 'club', 'date', 'location', 'participant_count', 'max_participants', 'created_by']
    list_filter = ['club', 'date', 'created_at']
    search_fields = ['title', 'description', 'location']
    readonly_fields = ['created_at', 'updated_at', 'participant_count']
    
    fieldsets = (
        ('Basic Info', {'fields': ('title', 'description', 'club')}),
        ('Schedule', {'fields': ('date', 'location')}),
        ('Capacity', {'fields': ('max_participants', 'participant_count')}),
        ('Meta', {'fields': ('created_by', 'created_at', 'updated_at'), 'classes': ('collapse',)}),
    )


@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    """Event registration admin."""
    list_display = ['user', 'event', 'registered_at']
    list_filter = ['event', 'registered_at']
    search_fields = ['user__username', 'event__title']
    readonly_fields = ['registered_at']
