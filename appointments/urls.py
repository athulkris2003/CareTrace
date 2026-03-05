from django.urls import path
from .views import update_appointment_status
from .views import book_appointment, my_appointments

urlpatterns = [
    path('book/', book_appointment, name='book_appointment'),
    path('my/', my_appointments, name='my_appointments'),
    path('update-status/<int:appointment_id>/<str:status>/', 
         update_appointment_status, 
         name='update_appointment_status'),
    path('book/<int:doctor_id>/', 
         book_appointment, 
         name='book_appointment_with_doctor'),
]
