from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Appointment
from .serializers import AppointmentSerializer
from .permissions import IsPatientOrDoctor

class AppointmentListCreateView(generics.ListCreateAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated, IsPatientOrDoctor]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'doctor':
            return Appointment.objects.filter(doctor__user=user)
        elif user.role == 'patient':
            return Appointment.objects.filter(patient__user=user)
        elif user.role == 'admin':
            return Appointment.objects.all()
        return Appointment.objects.none()


class AppointmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated, IsPatientOrDoctor]

    def update(self, request, *args, **kwargs):
        appointment = self.get_object()
        user = request.user

        if user.role == 'doctor' and 'status' in request.data:
            if request.data['status'] not in ['approved', 'completed', 'cancelled']:
                return Response({'error': 'Invalid status update'}, status=status.HTTP_400_BAD_REQUEST)
            appointment.status = request.data['status']
            appointment.save()
            return Response(AppointmentSerializer(appointment).data)
        elif user.role == 'patient':
            return Response({'error': 'Patients cannot change status'}, status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)
