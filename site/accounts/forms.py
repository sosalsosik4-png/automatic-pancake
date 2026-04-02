from django import forms
from django.conf import settings
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import User

BASE_INPUT = {"class": "form-control"}

class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs=BASE_INPUT))
    password = forms.CharField(widget=forms.PasswordInput(attrs=BASE_INPUT))

class StudentRegisterForm(UserCreationForm):
    student_id = forms.CharField(required=False, widget=forms.TextInput(attrs=BASE_INPUT))

    class Meta:
        model = User
        fields = ('username', 'student_id', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.student_id = self.cleaned_data.get('student_id') or None
        user.role = User.Roles.STUDENT
        if commit:
            user.save()
        return user

class AdminRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs=BASE_INPUT))
    invite_code = forms.CharField(widget=forms.PasswordInput(attrs=BASE_INPUT))

    class Meta:
        model = User
        fields = ('username', 'email', 'invite_code', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')

    def clean_invite_code(self):
        code = self.cleaned_data['invite_code']
        if code != settings.ADMIN_INVITE_CODE:
            raise forms.ValidationError('Неверный инвайт-код.')
        return code

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.role = User.Roles.ADMIN
        user.is_staff = True
        if commit:
            user.save()
        return user

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'student_id', 'group_name', 'avatar', 'bio', 'preferred_language', 'preferred_theme')
        widgets = {
            'first_name': forms.TextInput(attrs=BASE_INPUT),
            'last_name': forms.TextInput(attrs=BASE_INPUT),
            'email': forms.EmailInput(attrs=BASE_INPUT),
            'student_id': forms.TextInput(attrs=BASE_INPUT),
            'group_name': forms.TextInput(attrs=BASE_INPUT),
            'avatar': forms.URLInput(attrs=BASE_INPUT),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'preferred_language': forms.Select(attrs=BASE_INPUT),
            'preferred_theme': forms.Select(attrs=BASE_INPUT),
        }
