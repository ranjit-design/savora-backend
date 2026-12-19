from django.db import models
from apps.core.models import UUIDModel, TimeStampedModel, Restaurant
from apps.accounts.models import CustomerProfile

class DiningTable(UUIDModel, TimeStampedModel):
    ZONE_CHOICES = [
        ('MAIN', 'Main Dining Room'),
        ('PATIO', 'Outdoor Patio'),
        ('PRIVATE', 'Private Dining'),
        ('CHEF_COUNTER', "Chef's Counter"),
    ]

    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='tables', null=True, blank=True)
    table_number = models.CharField(max_length=20, unique=True)
    seating_capacity = models.IntegerField()
    zone = models.CharField(max_length=20, choices=ZONE_CHOICES, default='MAIN')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Table {self.table_number} ({self.get_zone_display()})"

class Reservation(UUIDModel, TimeStampedModel):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('HELD', 'Held'),
        ('CONFIRMED', 'Confirmed'),
        ('SEATED', 'Seated'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='reservations', null=True, blank=True)
    customer = models.ForeignKey(CustomerProfile, on_delete=models.CASCADE, related_name='reservations')
    table = models.ForeignKey(DiningTable, on_delete=models.SET_NULL, null=True, related_name='reservations')
    reservation_datetime = models.DateTimeField()
    party_size = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    deposit_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0.0)
    special_requests = models.TextField(blank=True)
    dietary_requirements = models.TextField(blank=True)

    def __str__(self):
        return f"Reservation {self.id} - {self.customer} at {self.reservation_datetime}"

class EventInquiry(UUIDModel, TimeStampedModel):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('REVIEWING', 'Reviewing'),
        ('CONTACTED', 'Contacted'),
        ('RESOLVED', 'Resolved'),
    ]

    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='inquiries')
    customer = models.ForeignKey(CustomerProfile, on_delete=models.CASCADE, related_name='inquiries')
    date_of_event = models.CharField(max_length=100)
    number_of_guests = models.CharField(max_length=50)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')

    def __str__(self):
        return f"Inquiry by {self.customer} for {self.restaurant} on {self.date_of_event}"
