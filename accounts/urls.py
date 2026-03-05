from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import doctor_appointment_detail, signup_view, dashboard
from .views import doctor_dashboard


urlpatterns = [
    path('signup/', signup_view, name='signup'),
    path('login/', LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('doctor-dashboard/', doctor_dashboard, name='doctor_dashboard'),
    path(
    'doctor/appointment/<int:appointment_id>/',
    doctor_appointment_detail,
    name='doctor_appointment_detail'
    ),
]
