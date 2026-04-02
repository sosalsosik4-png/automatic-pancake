from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Extra', {'fields': ('role', 'student_id', 'group_name', 'avatar', 'bio', 'preferred_language', 'preferred_theme')}),
    )
    list_display = ('username', 'email', 'role', 'group_name', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')
