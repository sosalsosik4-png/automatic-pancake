from django.urls import path
from .views import UserLoginView, logout_view, profile_view, register_admin, register_student

app_name = 'accounts'

urlpatterns = [
    path('login/', UserLoginView.as_view(), name='login'),
    path('register/', register_student, name='register'),
    path('admin-register/', register_admin, name='admin_register'),
    path('profile/', profile_view, name='profile'),
    path('logout/', logout_view, name='logout'),
]
