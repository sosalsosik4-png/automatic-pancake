from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Roles(models.TextChoices):
        STUDENT = 'student', 'Student'
        TEACHER = 'teacher', 'Teacher'
        ADMIN = 'admin', 'Admin'

    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.STUDENT)
    student_id = models.CharField(max_length=32, blank=True, null=True)
    group_name = models.CharField(max_length=64, blank=True, null=True)
    avatar = models.URLField(blank=True)
    bio = models.TextField(blank=True)
    preferred_language = models.CharField(max_length=8, default='ru')
    preferred_theme = models.CharField(max_length=8, default='dark')

    @property
    def is_student(self):
        return self.role == self.Roles.STUDENT

    @property
    def is_teacher_role(self):
        return self.role == self.Roles.TEACHER

    @property
    def is_role_admin(self):
        return self.role == self.Roles.ADMIN
