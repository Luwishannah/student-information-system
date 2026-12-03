from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentProfileForm
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator

from .models import Student
from .forms import StudentForm


# READ + SEARCH + FILTER + PAGINATION
def student_list(request):

    students = Student.objects.all().order_by('id')

    search = request.GET.get('search', '').strip()
    course = request.GET.get('course', '')
    year = request.GET.get('year', '')

    # SEARCH
    if search:
        students = students.filter(
            Q(hljbb_student_id__icontains=search) |
            Q(hljbb_first_name__icontains=search) |
            Q(hljbb_last_name__icontains=search)
        )

    # FILTER BY COURSE
    if course:
        students = students.filter(hljbb_course=course)

    # FILTER BY YEAR LEVEL
    if year:
        students = students.filter(hljbb_year_level=year)

    # COURSE OPTIONS
    courses = Student.objects.values_list(
        'hljbb_course', flat=True
    ).distinct()

    # PAGINATION - 10 RECORDS PER PAGE
    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'courses': courses,
        'search': search,
        'selected_course': course,
        'selected_year': year,
        'total_students': Student.objects.count(),
    }

    return render(
        request,
        'students/student_list.html',
        context
    )


# CREATE
def student_create(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Add Student'
    })


# UPDATE
def student_update(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Update Student'
    })


# DELETE
def student_delete(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'students/student_confirm_delete.html',
        {'student': student}
    )

def student_login(request):
    if request.user.is_authenticated:
        if hasattr(request.user, 'student_profile'):
            return redirect('student_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            if hasattr(user, 'student_profile'):
                login(request, user)
                return redirect('student_dashboard')
            else:
                messages.error(
                    request,
                    'This account is not connected to a student profile.'
                )
        else:
            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(request, 'students/login.html')


@login_required(login_url='student_login')
def student_dashboard(request):
    student = get_object_or_404(
        Student,
        user=request.user
    )

    return render(request, 'students/student_dashboard.html', {
        'student': student
    })


@login_required(login_url='student_login')
def student_edit_profile(request):
    student = get_object_or_404(
        Student,
        user=request.user
    )

    if request.method == 'POST':
        form = StudentProfileForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your profile has been updated successfully!'
            )
            return redirect('student_dashboard')
    else:
        form = StudentProfileForm(instance=student)

    return render(request, 'students/student_profile_form.html', {
        'form': form,
        'student': student
    })


@login_required(login_url='student_login')
def student_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('student_login')

    return redirect('student_dashboard')
