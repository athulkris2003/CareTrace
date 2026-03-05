from django import forms
from .models import SymptomEntry, Symptom


class SymptomEntryForm(forms.ModelForm):

    custom_symptom = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Or type a new symptom...'
        })
    )

    class Meta:
        model = SymptomEntry
        fields = ['symptom', 'custom_symptom', 'severity', 'notes', 'image']

        widgets = {
            # 👇 IMPORTANT FIX HERE
            'symptom': forms.Select(attrs={
                'class': 'form-select',
                'required': False   # remove browser required validation
            }),

            'severity': forms.Select(attrs={
                'class': 'form-select'
            }),

            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Optional notes about your condition...'
            }),

            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # 👇 THIS disables Django's default required validation
        self.fields['symptom'].required = False

    def clean(self):
        cleaned_data = super().clean()
        symptom = cleaned_data.get('symptom')
        custom_symptom = cleaned_data.get('custom_symptom')

        if not symptom and not custom_symptom:
            raise forms.ValidationError(
                "Please select a symptom OR type a new one."
            )

        return cleaned_data
