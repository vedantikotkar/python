# models.py
from django.db import models

class Student(models.Model):
    roll_no = models.IntegerField()
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)
    email = models.EmailField()

# forms.py
from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

# views.py
from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student

def home(request):
    students = Student.objects.all()
    return render(request, 'home.html',
                  {'students': students})

def add(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'form.html', {'form': form})



# python -m django startproject student_project
#cd student_project
#python manage.py startapp students
# python manage.py makemigrations
# python manage.py migrate
# python manage.py runserver