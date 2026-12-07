from django import forms
from .models import Teacher

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['first_name', 'last_name', 'email', 'subject', 'date_hired']
        widgets = {
            'date_hired': forms.DateInput(attrs={'type': 'date'}),
        }