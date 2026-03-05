from django.urls import path
from .views import symptom_list, symptom_create, symptom_delete

urlpatterns = [
    path('', symptom_list, name='symptom_list'),
    path('add/', symptom_create, name='symptom_add'),
    path('delete/<int:id>/', symptom_delete, name='symptom_delete'),
]
