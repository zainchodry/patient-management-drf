from rest_framework import generics, permissions
from .models import Specialization, DoctorProfile, DoctorAvailability
from .serializers import (
    SpecializationSerializer, DoctorProfileSerializer, DoctorAvailabilitySerializer
)
from .permissions import IsDoctorOrReadOnly


class SpecializationListCreateView(generics.ListCreateAPIView):
    queryset = Specialization.objects.all()
    serializer_class = SpecializationSerializer
    permission_classes = [permissions.IsAuthenticated]


class DoctorProfileListCreateView(generics.ListCreateAPIView):
    queryset = DoctorProfile.objects.all()
    serializer_class = DoctorProfileSerializer
    permission_classes = [permissions.IsAuthenticated, IsDoctorOrReadOnly]

    def get_queryset(self):
        return DoctorProfile.objects.all()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class DoctorProfileDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = DoctorProfile.objects.all()
    serializer_class = DoctorProfileSerializer
    permission_classes = [permissions.IsAuthenticated, IsDoctorOrReadOnly]


class DoctorAvailabilityListCreateView(generics.ListCreateAPIView):
    serializer_class = DoctorAvailabilitySerializer
    permission_classes = [permissions.IsAuthenticated, IsDoctorOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'doctor':
            return DoctorAvailability.objects.filter(doctor__user=user)
        return DoctorAvailability.objects.all()

    def perform_create(self, serializer):
        doctor_profile = DoctorProfile.objects.get(user=self.request.user)
        serializer.save(doctor=doctor_profile)
