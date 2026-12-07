from django.db import migrations


def fill_teacher_ids(apps, schema_editor):
    Teacher = apps.get_model('teachers', 'Teacher')
    counters = {}

    for teacher in Teacher.objects.filter(teacher_id__isnull=True).order_by('id'):
        # use the hired year if present, otherwise 26
        year = teacher.date_hired.strftime('%y') if teacher.date_hired else '26'
        prefix = f"{year}-SC-"

        if prefix not in counters:
            last = (
                Teacher.objects.filter(teacher_id__startswith=prefix)
                .order_by('-teacher_id')
                .first()
            )
            counters[prefix] = int(last.teacher_id.split('-')[-1]) if last else 0

        counters[prefix] += 1
        teacher.teacher_id = f"{prefix}{counters[prefix]:04d}"
        teacher.save(update_fields=['teacher_id'])


class Migration(migrations.Migration):

    dependencies = [
        ('teachers', '0002_teacher_course_teacher_middle_name_and_more'),
    ]

    operations = [
        migrations.RunPython(fill_teacher_ids, migrations.RunPython.noop),
    ]