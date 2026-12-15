from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student
from .forms import StudentForm


def student_list(request):
    q = request.GET.get('q', '')

    students = Student.objects.filter(
        name__icontains=q
    ).order_by('roll_no')

    return render(request, 'students/list.html', {
        'students': students,
        'q': q
    })


def student_add(request):
    form = StudentForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Student added successfully!')
        return redirect('student_list')

    return render(request, 'students/form.html', {
        'form': form,
        'title': 'Add Student'
    })


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    form = StudentForm(request.POST or None, instance=student)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Student updated successfully!')
        return redirect('student_list')

    return render(request, 'students/form.html', {
        'form': form,
        'title': 'Edit Student'
    })


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('student_list')

    return render(request, 'students/confirm_delete.html', {
        'student': student
    })