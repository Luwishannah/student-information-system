from django import forms
from django.db.models import Q
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'hljbb_first_name',
            'hljbb_middle_name',
            'hljbb_last_name',
            'hljbb_course',
            'hljbb_year_level',
            'hljbb_email',
            'hljbb_contact_number',
            'hljbb_address',
        ]

        labels = {
            'hljbb_first_name': 'First Name',
            'hljbb_middle_name': 'Middle Name (Optional)',
            'hljbb_last_name': 'Last Name',
            'hljbb_course': 'Course',
            'hljbb_year_level': 'Year Level',
            'hljbb_email': 'Email Address',
            'hljbb_contact_number': 'Contact Number',
            'hljbb_address': 'Address',
        }

        widgets = {
            'hljbb_first_name': forms.TextInput(attrs={
                'placeholder': 'Enter first name'
            }),

            'hljbb_middle_name': forms.TextInput(attrs={
                'placeholder': 'Enter middle name (optional)'
            }),

            'hljbb_last_name': forms.TextInput(attrs={
                'placeholder': 'Enter last name'
            }),

            'hljbb_course': forms.TextInput(attrs={
                'list': 'course-options',
                'placeholder': 'Select or type a course',
                'autocomplete': 'off',
            }),

            'hljbb_year_level': forms.NumberInput(attrs={
                'placeholder': 'Enter year level',
                'min': 1,
                'max': 4
            }),

            'hljbb_email': forms.EmailInput(attrs={
                'placeholder': 'Enter email address'
            }),

            'hljbb_contact_number': forms.TextInput(attrs={
                'placeholder': 'Enter contact number'
            }),

            'hljbb_address': forms.TextInput(attrs={
                'placeholder': 'Enter address'
            }),
        }

    # Check duplicate email
    def clean_hljbb_email(self):

        email = self.cleaned_data.get('hljbb_email')

        existing = Student.objects.filter(
            hljbb_email__iexact=email
        )

        # Allow the current student's existing email when editing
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
    def clean_hljbb_middle_name(self):

        middle_name = self.cleaned_data.get('hljbb_middle_name')

        return middle_name.strip() or None if middle_name else None

    # Year level must be between 1 and 4
    def clean_hljbb_year_level(self):

        year = self.cleaned_data['hljbb_year_level']

        if year < 1 or year > 4:
            raise forms.ValidationError(
                "Year level must be between 1 and 4."
            )

        return year

    # Check duplicate full name
    def clean(self):

        cleaned_data = super().clean()

        first_name = cleaned_data.get('hljbb_first_name')
        middle_name = cleaned_data.get('hljbb_middle_name')
        last_name = cleaned_data.get('hljbb_last_name')

        if first_name and last_name:

            existing = Student.objects.filter(
                hljbb_first_name__iexact=first_name.strip(),
                hljbb_last_name__iexact=last_name.strip(),
            )

            if middle_name:
                existing = existing.filter(
                    hljbb_middle_name__iexact=middle_name.strip()
                )
            else:
                existing = existing.filter(
                    Q(hljbb_middle_name__isnull=True) |
                    Q(hljbb_middle_name='')
                )

            # Exclude current record when editing
            if self.instance.pk:
                existing = existing.exclude(
                    pk=self.instance.pk
                )

            if existing.exists():
                raise forms.ValidationError(
                    "A student with the same full name already exists."
                )

        return cleaned_data


# Student Profile Form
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

    def clean_hljbb_email(self):

        email = self.cleaned_data.get('hljbb_email')

        existing = Student.objects.filter(
            hljbb_email__iexact=email
        ).exclude(
            pk=self.instance.pk
        )

        if existing.exists():
            raise forms.ValidationError(
                "This email is already registered. Please use another email."
            )

        return email