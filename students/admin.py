
from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'hljbb_student_id',
        'hljbb_first_name',
        'hljbb_last_name',
        'hljbb_course',
        'hljbb_year_level',
        'user',
    )

    search_fields = (
        'hljbb_student_id',
        'hljbb_first_name',
        'hljbb_last_name',
    )

    list_filter = (
        'hljbb_course',
        'hljbb_year_level',
    )
