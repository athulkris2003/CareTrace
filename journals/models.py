from django.db import models
from django.contrib.auth.models import User


class Symptom(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class SymptomEntry(models.Model):

    SEVERITY_CHOICES = (
        ('mild', 'Mild'),
        ('moderate', 'Moderate'),
        ('severe', 'Severe'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    symptom = models.ForeignKey(Symptom, on_delete=models.CASCADE)

    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES,
        default='mild'
    )

    notes = models.TextField(blank=True)

    image = models.ImageField(
        upload_to='symptom_images/',
        null=True,
        blank=True
    )

    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.symptom.name}"
