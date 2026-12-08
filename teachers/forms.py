from django import forms
from django.db.models import Q
from .models import Teacher


class TeacherForm(forms.ModelForm):

    class Meta:
        model = Teacher

        fields = [
            'first_name',
            'middle_name',
            'last_name',
            'email',
            'course',
            'subject',
            'date_hired',
            'address',
        ]

        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter first name',
            }),

            'middle_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter middle name (optional)',
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter last name',
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address',
            }),

            'course': forms.Select(attrs={
                'class': 'form-select',
            }),

            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter subject',
            }),

            'date_hired': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control',
            }),

            'address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter address',
            }),
        }

        labels = {
            'first_name': 'First Name',
            'middle_name': 'Middle Name (Optional)',
            'last_name': 'Last Name',
            'email': 'Email Address',
            'course': 'Course',
            'subject': 'Subject',
            'date_hired': 'Date Hired',
            'address': 'Address',
        }

    # Check duplicate email
    def clean_email(self):

        email = self.cleaned_data.get('email')

        existing = Teacher.objects.filter(
            email__iexact=email
        )

        # Allow the current teacher's email when editing
        if self.instance.pk:
            existing = existing.exclude(
                pk=self.instance.pk
            )

        if existing.exists():
            raise forms.ValidationError(
                "This email is already registered. Please use another email."
            )

        return email

    # Middle name is optional
    def clean_middle_name(self):

        middle_name = self.cleaned_data.get('middle_name')

        return middle_name.strip() or None if middle_name else None

    # Check duplicate full name
    def clean(self):

        cleaned_data = super().clean()

        first_name = cleaned_data.get('first_name')
        middle_name = cleaned_data.get('middle_name')
        last_name = cleaned_data.get('last_name')

        if first_name and last_name:

            existing = Teacher.objects.filter(
                first_name__iexact=first_name.strip(),
                last_name__iexact=last_name.strip(),
            )

            # Check middle name if provided
            if middle_name:
                existing = existing.filter(
                    middle_name__iexact=middle_name.strip()
                )

            # Check records with no middle name
            else:
                existing = existing.filter(
                    Q(middle_name__isnull=True) |
                    Q(middle_name='')
                )

            # Exclude current record when editing
            if self.instance.pk:
                existing = existing.exclude(
                    pk=self.instance.pk
                )

            if existing.exists():
                raise forms.ValidationError(
                    "A teacher with the same full name already exists."
                )

        return cleaned_data