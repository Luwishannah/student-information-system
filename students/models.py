from django.db import models
from django.conf import settings
from django.utils import timezone
from django.core.validators import MinLengthValidator, RegexValidator


name_letters_only = RegexValidator(
    regex=r"^[A-Za-zÑñ\s\-\.']+$",
    message="Letters only, please.",
)


class Student(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='student_profile'
    )

    hljbb_student_id = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        editable=False,
    )

    hljbb_first_name = models.CharField(
        max_length=100,
        validators=[
            MinLengthValidator(2),
            name_letters_only
        ],
    )

    hljbb_middle_name = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        validators=[name_letters_only],
    )

    hljbb_last_name = models.CharField(
        max_length=100,
        validators=[
            MinLengthValidator(3),
            name_letters_only
        ],
    )

    hljbb_course = models.CharField(max_length=100)

    hljbb_year_level = models.IntegerField()

    hljbb_email = models.EmailField(unique=True)

    hljbb_contact_number = models.CharField(
        max_length=15,
        blank=True,
        default=''
    )

    # NEW: address
    hljbb_address = models.CharField(
        max_length=255,
        blank=True,
        default=''
    )

    @property
    def full_name(self):
        if self.hljbb_middle_name:
            return (
                f"{self.hljbb_first_name} "
                f"{self.hljbb_middle_name} "
                f"{self.hljbb_last_name}"
            )

        return (
            f"{self.hljbb_first_name} "
            f"{self.hljbb_last_name}"
        )

    def save(self, *args, **kwargs):

        if not self.hljbb_student_id:

            prefix = f"{timezone.now().strftime('%y')}-SC-"

            last = (
                Student.objects.filter(
                    hljbb_student_id__startswith=prefix
                )
                .order_by('-hljbb_student_id')
                .first()
            )

            next_number = (
                int(last.hljbb_student_id.split('-')[-1]) + 1
                if last else 1
            )

            self.hljbb_student_id = (
                f"{prefix}{next_number:04d}"
            )

        super().save(*args, **kwargs)

    def __str__(self):
        return self.full_name