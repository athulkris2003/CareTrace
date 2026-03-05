from django.contrib import admin

# Register your models here.
from .models import Symptom, SymptomEntry

admin.site.register(Symptom)
admin.site.register(SymptomEntry)