from rest_framework import serializers
from .models import Appointment
from doctors.models import DoctorProfile
from patients.models import PatientProfile
from datetime import time

class AppointmentSerializer(serializers.ModelSerializer):
    patient = serializers.StringRelatedField(read_only=True)
    doctor_name = serializers.CharField(source='doctor.user.username', read_only=True)
    specialization = serializers.CharField(source='doctor.specialization.name', read_only=True)

    class Meta:
        model = Appointment
        fields = [
            'id', 'patient', 'doctor', 'doctor_name', 'specialization',
            'appointment_date', 'start_time', 'end_time', 'reason',
            'status', 'created_at'
        ]
        read_only_fields = ['status', 'created_at']

    def validate(self, data):
        doctor = data['doctor']
        appointment_date = data['appointment_date']
        start_time = data['start_time']
        end_time = data['end_time']

        # Check doctor availability
        if not doctor.availabilities.filter(day_of_week=appointment_date.strftime('%A').lower()).exists():
            raise serializers.ValidationError("Doctor is not available on this day.")

        # Check overlapping appointments
        overlapping = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            start_time__lt=end_time,
            end_time__gt=start_time
        ).exists()

        if overlapping:
            raise serializers.ValidationError("This time slot is already booked.")

        if start_time >= end_time:
            raise serializers.ValidationError("End time must be after start time.")

        return data

    def create(self, validated_data):
        user = self.context['request'].user
        patient = PatientProfile.objects.get(user=user)
        validated_data['patient'] = patient
        return super().create(validated_data)
