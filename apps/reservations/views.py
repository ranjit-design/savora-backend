from rest_framework import viewsets, permissions
from .models import DiningTable, Reservation
from .serializers import DiningTableSerializer, ReservationSerializer
from apps.core.permissions import IsAdminOrReadOnly

class DiningTableViewSet(viewsets.ModelViewSet):
    queryset = DiningTable.objects.all()
    serializer_class = DiningTableSerializer
    permission_classes = [IsAdminOrReadOnly]

class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff or self.request.user.role == 'ADMIN':
            return Reservation.objects.all()
        if self.request.user.role == 'RESTAURANT_OWNER':
            return Reservation.objects.filter(restaurant__owner=self.request.user)
        return Reservation.objects.filter(customer__user=self.request.user)

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from apps.accounts.models import CustomUser, CustomerProfile
from apps.core.models import Restaurant
from .models import EventInquiry
from .serializers import EventInquirySerializer
import string
import random

class EventInquiryViewSet(viewsets.ModelViewSet):
    queryset = EventInquiry.objects.all()
    serializer_class = EventInquirySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff or self.request.user.role == 'ADMIN':
            return EventInquiry.objects.all()
        if self.request.user.role == 'RESTAURANT_OWNER':
            return EventInquiry.objects.filter(restaurant__owner=self.request.user)
        return EventInquiry.objects.filter(customer__user=self.request.user)

    def perform_create(self, serializer):
        customer_profile, _ = CustomerProfile.objects.get_or_create(user=self.request.user)
        serializer.save(customer=customer_profile)
