from rest_framework import serializers
from .models import PatientProfile, MedicalHistory




class MedicalHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalHistory
        fields = ['id', 'condition', 'diagnosis_date', 'treatment', 'doctor_notes']



class PatientProfileSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    medical_history = MedicalHistorySerializer(many=True, read_only=True)

    class Meta:
        model = PatientProfile
        fields = ['id', 'user', 'date_of_birth', 'gender', 'phone', 'address', 'emergency_contact', 'medical_history']
