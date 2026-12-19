from django.db import models
from apps.core.models import UUIDModel, TimeStampedModel
from apps.reservations.models import Reservation
from apps.menus.models import MenuItem

class POSSyncLog(UUIDModel, TimeStampedModel):
    reservation = models.ForeignKey(Reservation, on_delete=models.SET_NULL, null=True, blank=True)
    sync_type = models.CharField(max_length=50)
    payload = models.JSONField(null=True, blank=True)
    status = models.CharField(max_length=50)
    error_message = models.TextField(blank=True)

    def __str__(self):
        return f"Sync {self.id} - {self.status}"

class POSMapping(UUIDModel, TimeStampedModel):
    internal_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, related_name='pos_mappings')
    external_id = models.CharField(max_length=100)
    pos_system = models.CharField(max_length=100)

    def __str__(self):
        return f"Mapping {self.internal_item} -> {self.external_id} ({self.pos_system})"
