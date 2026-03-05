from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now

from .forms import SignUpForm
from appointments.models import Appointment
from journals.models import SymptomEntry
from doctors.models import DoctorProfile

from django.shortcuts import get_object_or_404




def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # Set role
            user.profile.role = form.cleaned_data['role']
            user.profile.save()

            # Auto-create DoctorProfile if role is doctor
            if user.profile.role == 'doctor':
                DoctorProfile.objects.create(
                    user=user,
                    experience_years=0,
                    consultation_fee=0,
                    available=False
                )

            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()

    return render(request, 'accounts/signup.html', {'form': form})



# PATIENT DASHBOARD

@login_required
def dashboard(request):

    if request.user.profile.role == 'doctor':
        return redirect('doctor_dashboard')

    total_logs = SymptomEntry.objects.filter(
        user=request.user
    ).count()

    upcoming_appointments = Appointment.objects.filter(
        patient=request.user,
        date__gte=now().date(),
        status='Confirmed'  # Make sure status matches model choices
    ).count()

    last_entry = SymptomEntry.objects.filter(
        user=request.user
    ).order_by('-date').first()

    recent_entries = SymptomEntry.objects.filter(
        user=request.user
    ).order_by('-date')[:3]

    context = {
        'total_logs': total_logs,
        'upcoming_appointments': upcoming_appointments,
        'last_symptom': last_entry.symptom.name if last_entry else None,
        'recent_entries': recent_entries,
    }

    return render(
        request,
        'accounts/patient_dashboard.html',
        context
    )



# DOCTOR DASHBOARD

@login_required
def doctor_dashboard(request):

    if request.user.profile.role != 'doctor':
        return redirect('dashboard')

    appointments = Appointment.objects.filter(
        doctor__user=request.user
    ).order_by('date', 'time')

    total = appointments.count()
    pending = appointments.filter(status='Pending').count()
    confirmed = appointments.filter(status='Confirmed').count()
    cancelled = appointments.filter(status='Cancelled').count()

    context = {
        'appointments': appointments,
        'total': total,
        'pending': pending,
        'confirmed': confirmed,
        'cancelled': cancelled,
    }

    return render(
        request,
        'accounts/doctor_dashboard.html',
        context
    )

@login_required
def doctor_appointment_detail(request, appointment_id):

    if request.user.profile.role != 'doctor':
        return redirect('dashboard')

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        doctor__user=request.user
    )

    patient = appointment.patient

    # Patient symptom history
    symptoms = SymptomEntry.objects.filter(
        user=patient
    ).order_by('-date')

    context = {
        'appointment': appointment,
        'patient': patient,
        'symptoms': symptoms,
    }

    return render(
        request,
        'accounts/doctor_appointment_detail.html',
        context
    )   
