from django.urls import path
from .views import (
    PatientProfileListCreateView,
    PatientProfileDetailView,
    MedicalHistoryListCreateView
)




urlpatterns = [
    path('', PatientProfileListCreateView.as_view(), name='patient_list_create'),
    path('<int:pk>/', PatientProfileDetailView.as_view(), name='patient_detail'),
    path('history/', MedicalHistoryListCreateView.as_view(), name='medical_history'),
]
