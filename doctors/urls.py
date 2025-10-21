from django.urls import path
from .views import (
    SpecializationListCreateView,
    DoctorProfileListCreateView,
    DoctorProfileDetailView,
    DoctorAvailabilityListCreateView
)



urlpatterns = [
    path('specializations/', SpecializationListCreateView.as_view(), name='specializations'),
    path('profiles/', DoctorProfileListCreateView.as_view(), name='doctor_profiles'),
    path('profiles/<int:pk>/', DoctorProfileDetailView.as_view(), name='doctor_profile_detail'),
    path('availability/', DoctorAvailabilityListCreateView.as_view(), name='doctor_availability'),
]
