from django.urls import path
from .views import doctor_list, edit_doctor_profile

urlpatterns = [
    path('', doctor_list, name='doctor_list'),
    path('profile/edit/', edit_doctor_profile, name='edit_doctor_profile'),
]
