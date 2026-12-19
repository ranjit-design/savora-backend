from django.db import models
from django.contrib.auth.models import AbstractUser
from apps.core.models import UUIDModel, TimeStampedModel

class CustomUser(AbstractUser, UUIDModel):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        RESTAURANT_OWNER = 'RESTAURANT_OWNER', 'Restaurant Owner'
        CUSTOMER = 'CUSTOMER', 'Customer'

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CUSTOMER)
    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def save(self, *args, **kwargs):
        if self.is_superuser:
            self.role = self.Role.ADMIN
        if self.role == self.Role.ADMIN:
            self.is_staff = True
            self.is_superuser = True
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email

class DietaryPreference(UUIDModel, TimeStampedModel):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class CustomerProfile(UUIDModel, TimeStampedModel):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=20, blank=True)
    vip_status = models.BooleanField(default=False)
    loyalty_points = models.IntegerField(default=0)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Profile for {self.user.email}"

class FavoriteRestaurant(UUIDModel, TimeStampedModel):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='favorite_restaurants')
    restaurant = models.ForeignKey('core.Restaurant', on_delete=models.CASCADE, related_name='favorited_by')

    class Meta:
        unique_together = ('user', 'restaurant')

    def __str__(self):
        return f"{self.user.email} -> {self.restaurant.name}"
