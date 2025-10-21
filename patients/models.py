from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()



class PatientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='patient_profile')
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')], blank=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    emergency_contact = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"Patient Profile - {self.user.username}"



class MedicalHistory(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE, related_name='medical_history')
    condition = models.CharField(max_length=255)
    diagnosis_date = models.DateField()
    treatment = models.TextField(blank=True)
    doctor_notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.patient.user.username} - {self.condition}"
