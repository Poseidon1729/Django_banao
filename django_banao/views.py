from django.shortcuts import render
from django_banao.forms import CustomPatientUserCreationForm, CustomDoctorUserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    return render(request, 'home.html')

def patient_register_view(request):
    if request.method == 'POST':
        form = CustomPatientUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')  # or your desired URL
    else:
        form = CustomPatientUserCreationForm()
    return render(request, 'signup.html', {'form': form})

def doctor_register_view(request):
    if request.method == 'POST':
        form = CustomDoctorUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')  # or your desired URL
    else:
        form = CustomPatientUserCreationForm()
    return render(request, 'signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/')  # or wherever you want to redirect
        else:
            return render(request, 'login.html', {'form': form})
    else:
        form = AuthenticationForm()
        return render(request, 'login.html', {'form': form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')  # or wherever you want to redirect
    return render(request, 'logout.html')  # or any template you want to show before logout confirmation

