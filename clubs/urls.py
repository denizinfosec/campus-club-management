from django.urls import path
from . import views

app_name = 'clubs'

urlpatterns = [
    path('', views.club_list, name='list'),
    path('<int:club_id>/', views.club_detail, name='detail'),
    path('create/', views.create_club, name='create'),
    path('<int:club_id>/edit/', views.edit_club, name='edit'),
    path('<int:club_id>/join/', views.join_club, name='join'),
    path('<int:club_id>/leave/', views.leave_club, name='leave'),
    path('<int:club_id>/members/', views.club_members, name='members'),
    path('dashboard/manager/', views.manager_dashboard, name='manager_dashboard'),
]
