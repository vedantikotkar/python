from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Course


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course
        fields = ['title', 'description', 'fees']

    def clean_fees(self):
        fees = self.cleaned_data['fees']

        if fees <= 0:
            raise forms.ValidationError(
                "Fees must be greater than zero."
            )

        return fees


class StudentRegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]