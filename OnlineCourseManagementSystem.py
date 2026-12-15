# models.py
from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    title = models.CharField(max_length=100)
    fees = models.DecimalField(max_digits=8, decimal_places=2)

class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

# views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Course, Enrollment

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect('home')
    return render(request, 'register.html', {'form': form})

@login_required
def home(request):
    return render(request, 'home.html',
                  {'courses': Course.objects.all()})

@login_required
def enroll(request, pk):
    course = Course.objects.get(pk=pk)
    Enrollment.objects.get_or_create(
        student=request.user, course=course)
    return redirect('home')


#python -m pip install django djangorestframework
#python -m django startproject course_project
# cd course_project
# python manage.py startapp courses
# python manage.py makemigrations
# python manage.py migrate
# python manage.py createsuperuser
# python manage.py runserver