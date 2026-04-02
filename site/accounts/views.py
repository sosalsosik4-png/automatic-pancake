from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .forms import AdminRegisterForm, LoginForm, ProfileUpdateForm, StudentRegisterForm

class UserLoginView(LoginView):
    template_name = 'accounts/login.html'
    authentication_form = LoginForm

@require_http_methods(['GET', 'POST'])
def register_student(request):
    if request.user.is_authenticated:
        return redirect('diary:dashboard')
    form = StudentRegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Аккаунт студента создан.')
        return redirect('diary:dashboard')
    return render(request, 'accounts/register.html', {'form': form})

@require_http_methods(['GET', 'POST'])
def register_admin(request):
    if request.user.is_authenticated:
        return redirect('diary:dashboard')
    form = AdminRegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Админ-аккаунт создан. Доступ в /admin/ открыт.')
        return redirect('diary:dashboard')
    return render(request, 'accounts/admin_register.html', {'form': form})

@login_required
@require_http_methods(['GET', 'POST'])
def profile_view(request):
    form = ProfileUpdateForm(request.POST or None, instance=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Профиль обновлён.')
        return redirect('accounts:profile')
    return render(request, 'accounts/profile.html', {'form': form})

@require_http_methods(['POST'])
def logout_view(request):
    logout(request)
    return redirect('home')
