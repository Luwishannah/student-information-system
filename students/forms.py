
from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = '__all__'

    def clean_hljbb_year_level(self):
        year = self.cleaned_data['hljbb_year_level']

        if year < 1 or year > 4:
            raise forms.ValidationError(
                "Year level must be between 1 and 4."
            )

        return year

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'hljbb_first_name',
            'hljbb_last_name',
            'hljbb_email',
            'hljbb_contact_number',
        ]

        widgets = {
            'hljbb_first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your first name'
            }),
            'hljbb_last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your last name'
            }),
            'hljbb_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email'
            }),
            'hljbb_contact_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your contact number'
            }),
        }
