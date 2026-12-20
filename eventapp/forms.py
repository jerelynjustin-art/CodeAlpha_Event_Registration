
from django import forms
from .models import Registration


class RegistrationForm(forms.ModelForm):

    class Meta:
        model = Registration
        fields = ['student_name', 'student_email', 'event']

        widgets = {
            'student_name': forms.TextInput(
                attrs={'placeholder': 'Enter your full name'}
            ),
            'student_email': forms.EmailInput(
                attrs={'placeholder': 'Enter your email'}
            ),
        }
