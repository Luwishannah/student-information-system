from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models
from django.utils import timezone

name_letters_only = RegexValidator(
    regex=r"^[A-Za-zÑñ\s\-\.']+$",
    message="Letters only, please.",
)


class Teacher(models.Model):
    COURSE_CHOICES = [
        ('BSIT', 'BSIT'),
        ('BSAI', 'BSAI'),
        ('BSCS', 'BSCS'),
        ('BSED', 'BSED'),
        ('BSBA', 'BSBA'),
    ]

    # Auto ID like 26-SC-0001 (unique, but not the primary key)
    teacher_id = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True,
        editable=False,
    )

    first_name = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(2), name_letters_only],
    )
    middle_name = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        validators=[name_letters_only],
    )
    last_name = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(3), name_letters_only],
    )

    email = models.EmailField(unique=True)
    course = models.CharField(max_length=20, choices=COURSE_CHOICES, blank=True, null=True)
    subject = models.CharField(max_length=100)
    date_hired = models.DateField(null=True, blank=True)

    # NEW: address
    address = models.CharField(max_length=255, blank=True, default='')

    @property
    def full_name(self):
        if self.middle_name:
            return f"{self.first_name} {self.middle_name} {self.last_name}"
        return f"{self.first_name} {self.last_name}"

    def save(self, *args, **kwargs):
        if not self.teacher_id:
            prefix = f"{timezone.now().strftime('%y')}-SC-"
            last = (
                Teacher.objects.filter(teacher_id__startswith=prefix)
                .order_by('-teacher_id')
                .first()
            )
            next_number = int(last.teacher_id.split('-')[-1]) + 1 if last else 1
            self.teacher_id = f"{prefix}{next_number:04d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.full_name