from rest_framework import viewsets, permissions
from .models import PaymentIntentRecord
from .serializers import PaymentIntentRecordSerializer

class PaymentIntentRecordViewSet(viewsets.ModelViewSet):
    queryset = PaymentIntentRecord.objects.all()
    serializer_class = PaymentIntentRecordSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return PaymentIntentRecord.objects.all()
        return PaymentIntentRecord.objects.filter(reservation__customer__user=self.request.user)
