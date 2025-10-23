from django.contrib import admin
from .models import User,PatientUser, DoctorUser
# Register your models here.

admin.site.register(User)
admin.site.register(PatientUser)
admin.site.register(DoctorUser)