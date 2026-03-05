from django.urls import path
from .views import symptom_insights

urlpatterns = [
    path('', symptom_insights, name='symptom_insights'),
]
