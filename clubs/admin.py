from django.contrib import admin
from .models import Club


@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    """Club admin."""
    list_display = ['name', 'manager', 'is_approved', 'member_count', 'created_at']
    list_filter = ['is_approved', 'created_at']
    search_fields = ['name', 'description', 'manager__username']
    readonly_fields = ['created_at', 'updated_at', 'member_count']
    
    fieldsets = (
        ('Basic Info', {'fields': ('name', 'description', 'logo')}),
        ('Management', {'fields': ('manager', 'is_approved')}),
        ('Members', {'fields': ('members', 'member_count')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
