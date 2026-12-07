
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Teacher
from .forms import TeacherForm


def teacher_list(request):
    search = request.GET.get('search', '').strip()
    selected_course = request.GET.get('course', '').strip()

    teachers = Teacher.objects.all().order_by('last_name', 'first_name')

    # SEARCH
    if search:
        teachers = teachers.filter(
            Q(teacher_id__icontains=search) |
            Q(first_name__icontains=search) |
            Q(middle_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(email__icontains=search) |
            Q(course__icontains=search) |
            Q(subject__icontains=search)
        )

    # COURSE FILTER
    valid_courses = dict(Teacher.COURSE_CHOICES)

    if selected_course in valid_courses:
        teachers = teachers.filter(course=selected_course)
    else:
        selected_course = ''

    filtered_count = teachers.count()
    total_teachers = Teacher.objects.count()

    # PAGINATION
    paginator = Paginator(teachers, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'teachers/teacher_list.html', {
        'page_obj': page_obj,
        'search': search,
        'selected_course': selected_course,
        'course_choices': Teacher.COURSE_CHOICES,
        'total_teachers': total_teachers,
        'filtered_count': filtered_count,
    })


def teacher_add(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm()

    return render(request, 'teachers/teacher_form.html', {
        'form': form,
        'title': 'Add New Teacher',
    })


def teacher_edit(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)

    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)

        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm(instance=teacher)

    return render(request, 'teachers/teacher_form.html', {
        'form': form,
        'teacher': teacher,
        'title': 'Edit Teacher',
    })


def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)

    if request.method == 'POST':
        teacher.delete()
        return redirect('teacher_list')

    return render(request, 'teachers/teacher_confirm_delete.html', {
        'teacher': teacher,
    })
