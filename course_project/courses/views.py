from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

from .models import Course, Enrollment
from .forms import CourseForm, StudentRegisterForm


is_admin = user_passes_test(
    lambda u: u.is_staff,
    login_url='login'
)


def register(request):
    form = StudentRegisterForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)

        return redirect('course_list')

    return render(request, 'courses/register.html', {
        'form': form
    })


@login_required
def course_list(request):
    courses = Course.objects.all()

    enrolled_ids = Enrollment.objects.filter(
        student=request.user
    ).values_list('course_id', flat=True)

    return render(request, 'courses/list.html', {
        'courses': courses,
        'enrolled_ids': enrolled_ids
    })


@login_required
def enroll(request, pk):
    if request.method == 'POST':
        course = get_object_or_404(Course, pk=pk)

        Enrollment.objects.get_or_create(
            student=request.user,
            course=course
        )

        messages.success(request, 'Course enrolled successfully!')

    return redirect('course_list')


@login_required
def my_courses(request):
    enrollments = Enrollment.objects.filter(
        student=request.user
    ).select_related('course')

    return render(request, 'courses/my_courses.html', {
        'enrollments': enrollments
    })


@is_admin
def course_add(request):
    form = CourseForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Course added successfully!')
        return redirect('course_list')

    return render(request, 'courses/form.html', {
        'form': form,
        'title': 'Add Course'
    })


@is_admin
def course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk)

    form = CourseForm(
        request.POST or None,
        instance=course
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Course updated successfully!')
        return redirect('course_list')

    return render(request, 'courses/form.html', {
        'form': form,
        'title': 'Edit Course'
    })


@is_admin
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Course deleted successfully!')
        return redirect('course_list')

    return render(request, 'courses/confirm_delete.html', {
        'course': course
    })