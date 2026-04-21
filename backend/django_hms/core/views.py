from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import *

@login_required
def dashboard(request):
    return render(request, 'core/dashboard.html')

@login_required
def patients(request):
    patients = Patient.objects.all()
    return render(request, 'core/patients.html', {'patients': patients})

@login_required
def appointments(request):
    appointments = Appointment.objects.all()
    return render(request, 'core/appointments.html', {'appointments': appointments})

# Add more views as needed