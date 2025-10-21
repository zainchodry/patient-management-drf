from rest_framework import generics, permissions
from .models import PatientProfile, MedicalHistory
from .serializers import PatientProfileSerializer, MedicalHistorySerializer
from .permissions import IsOwnerOrDoctor



class PatientProfileListCreateView(generics.ListCreateAPIView):
    queryset = PatientProfile.objects.all()
    serializer_class = PatientProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role in ['doctor', 'admin']:
            return PatientProfile.objects.all()
        return PatientProfile.objects.filter(user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PatientProfileDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PatientProfile.objects.all()
    serializer_class = PatientProfileSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrDoctor]



class MedicalHistoryListCreateView(generics.ListCreateAPIView):
    serializer_class = MedicalHistorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role in ['doctor', 'admin']:
            return MedicalHistory.objects.all()
        return MedicalHistory.objects.filter(patient__user=user)


    def perform_create(self, serializer):
        patient_profile = PatientProfile.objects.get(user=self.request.user)
        serializer.save(patient=patient_profile)
