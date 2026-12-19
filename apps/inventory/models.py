from django.db import models
from apps.core.models import UUIDModel, TimeStampedModel
from apps.menus.models import Ingredient

class InventoryItem(UUIDModel, TimeStampedModel):
    ingredient = models.OneToOneField(Ingredient, on_delete=models.CASCADE, related_name='inventory_record')
    quantity_on_hand = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    unit = models.CharField(max_length=50)
    low_stock_threshold = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)

    def __str__(self):
        return f"{self.ingredient.name} Inventory"

class StockMovement(UUIDModel, TimeStampedModel):
    MOVEMENT_TYPES = [
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
        ('ADJUSTMENT', 'Adjustment'),
    ]

    inventory_item = models.ForeignKey(InventoryItem, on_delete=models.CASCADE, related_name='movements')
    quantity_change = models.DecimalField(max_digits=10, decimal_places=2)
    movement_type = models.CharField(max_length=20, choices=MOVEMENT_TYPES)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.movement_type} of {self.quantity_change} for {self.inventory_item}"
