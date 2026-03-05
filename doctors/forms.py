from django import forms
from .models import DoctorProfile

class DoctorProfileForm(forms.ModelForm):
    class Meta:
        model = DoctorProfile
        fields = [
            'specialization',
            'bio',
            'experience_years',
            'consultation_fee',
            'available',
            'image',
        ]
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }
