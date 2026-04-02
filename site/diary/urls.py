from django.urls import path
from . import views

app_name = 'diary'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('courses/', views.course_list, name='course_list'),
    path('courses/<int:course_id>/', views.course_detail, name='course_detail'),
    path('grades/', views.grades_view, name='grades'),
    path('schedule/', views.schedule_view, name='schedule'),
    path('attendance/', views.attendance_view, name='attendance'),
    path('assignments/', views.assignments_view, name='assignments'),
    path('assignments/<int:assignment_id>/', views.assignment_detail, name='assignment_detail'),
    path('announcements/', views.announcements_view, name='announcements'),
    path('notifications/', views.notifications_view, name='notifications'),
    path('messages/', views.conversations_view, name='messages'),
    path('messages/<int:conversation_id>/', views.conversation_detail, name='conversation_detail'),
    path('teacher/', views.teacher_panel, name='teacher_panel'),
]
