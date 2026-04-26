from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator

User = get_user_model()


class Club(models.Model):
    """Club model for managing university clubs."""
    
    name = models.CharField(
        max_length=255,
        unique=True,
        help_text='Club name'
    )
    
    description = models.TextField(
        help_text='Club description'
    )
    
    
    manager = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='managed_clubs',
        help_text='Club manager (club owner)'
    )
    
    members = models.ManyToManyField(
        User,
        related_name='joined_clubs',
        blank=True,
        help_text='Club members'
    )
    
    is_approved = models.BooleanField(
        default=False,
        help_text='Is club approved by admin?'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Club'
        verbose_name_plural = 'Clubs'
    
    def __str__(self):
        return f"{self.name} {'(Approved)' if self.is_approved else '(Pending)'}"
    
    def member_count(self):
        """Return the number of members."""
        return self.members.count()
    
    def is_manager(self, user):
        """Check if user is club manager."""
        return self.manager == user
