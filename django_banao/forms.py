from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, PatientUser, DoctorUser


class CustomPatientUserCreationForm(UserCreationForm):
    class Meta:
        model = User  # ✅ use the actual User model
        fields = ['username', 'email', 'first_name', 'last_name', 'profile_picture', 'password1', 'password2','address',]

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            PatientUser.objects.create(user=user)  # ✅ create linked PatientUser profile
        return user


class CustomDoctorUserCreationForm(UserCreationForm):
    class Meta:
        model = User  # ✅ same here
        fields = ['username', 'email', 'first_name', 'last_name','profile_picture', 'password1', 'password2','address',]

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            DoctorUser.objects.create(user=user)  # ✅ create linked DoctorUser profile
        return user
