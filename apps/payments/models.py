from django.db import models
from apps.core.models import UUIDModel, TimeStampedModel
from apps.reservations.models import Reservation

class PaymentIntentRecord(UUIDModel, TimeStampedModel):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('SUCCEEDED', 'Succeeded'),
        ('FAILED', 'Failed'),
        ('REFUNDED', 'Refunded'),
    ]

    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE, related_name='payment')
    stripe_payment_intent_id = models.CharField(max_length=255, unique=True, blank=True, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default='USD')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    idempotency_key = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"Payment {self.id} for Reservation {self.reservation.id}"
