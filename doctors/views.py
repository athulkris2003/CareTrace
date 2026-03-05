from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import DoctorProfile
from .forms import DoctorProfileForm

def doctor_list(request):
    doctors = DoctorProfile.objects.filter(
        available=True,
        specialization__isnull=False
    )
    return render(request, 'doctors/doctor_list.html', {'doctors': doctors})

@login_required
def edit_doctor_profile(request):

    if request.user.profile.role != 'doctor':
        return redirect('dashboard')

    profile, created = DoctorProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = DoctorProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )
        if form.is_valid():
            form.save()
            return redirect('doctor_dashboard')
    else:
        form = DoctorProfileForm(instance=profile)

    return render(
        request,
        'doctors/edit_profile.html',
        {'form': form}
    )
