from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .forms import AppointmentForm
from .models import Appointment
from doctors.models import DoctorProfile


# ==============================
# PATIENT BOOK APPOINTMENT
# ==============================
@login_required
def book_appointment(request, doctor_id):
    doctor = get_object_or_404(DoctorProfile, id=doctor_id)

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user
            appointment.doctor = doctor
            # ❌ DO NOT manually set status
            # Model already defaults to 'pending'
            appointment.save()
            return redirect('my_appointments')
    else:
        form = AppointmentForm()

    return render(request, 'appointments/book_appointment.html', {
        'form': form,
        'doctor': doctor
    })


# ==============================
# PATIENT VIEW APPOINTMENTS
# ==============================
@login_required
def my_appointments(request):
    appointments = Appointment.objects.filter(
        patient=request.user
    ).order_by('-created_at')

    return render(request, 'appointments/my_appointments.html', {
        'appointments': appointments
    })


# ==============================
# DOCTOR UPDATE STATUS
# ==============================
@login_required
def update_appointment_status(request, appointment_id, status):

    appointment = get_object_or_404(Appointment, id=appointment_id)

    if appointment.doctor.user != request.user:
        return HttpResponseForbidden("Not allowed")

    if status == 'approve':
        appointment.status = 'confirmed'

    elif status == 'cancel':
        appointment.status = 'cancelled'

    appointment.save()

    return redirect('doctor_dashboard')
