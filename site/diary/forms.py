from django import forms
from .models import Message, Submission

class SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ('text', 'file')
        widgets = {
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Опиши свою работу, ссылки, примечания...'}),
            'file': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ('body',)
        widgets = {
            'body': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Напиши сообщение...'}),
        }
