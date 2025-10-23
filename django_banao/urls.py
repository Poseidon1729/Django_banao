from django.urls import path
from .views import home, login_view, logout_view, patient_register_view, doctor_register_view

urlpatterns = [
    path("", home, name="home"),
    path("patient_register_view/", patient_register_view, name="patient_register_view"),
    path("doctor_register_view/", doctor_register_view, name="doctor_register_view"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    
]
