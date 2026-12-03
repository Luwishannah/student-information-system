
from django.db import models
from django.conf import settings


class Student(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='student_profile'
    )

    hljbb_student_id = models.CharField(max_length=20, unique=True)
    hljbb_first_name = models.CharField(max_length=100)
    hljbb_last_name = models.CharField(max_length=100)
    hljbb_course = models.CharField(max_length=100)
    hljbb_year_level = models.IntegerField()
    hljbb_email = models.EmailField(blank=True, default='')
    hljbb_contact_number = models.CharField(
        max_length=15,
        blank=True,
        default=''
    )

    def __str__(self):
        return f"{self.hljbb_first_name} {self.hljbb_last_name}"
