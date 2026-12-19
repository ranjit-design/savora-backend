from django.db import models
from apps.core.models import UUIDModel, TimeStampedModel, Restaurant
from apps.accounts.models import DietaryPreference

class SeasonalMenu(UUIDModel, TimeStampedModel):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='seasonal_menus', null=True, blank=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Category(UUIDModel, TimeStampedModel):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    display_order = models.IntegerField(default=0)

    def __str__(self):
        return self.name

class MenuItem(UUIDModel, TimeStampedModel):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='menu_items', null=True, blank=True)
    menu = models.ForeignKey(SeasonalMenu, on_delete=models.CASCADE, related_name='items')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='items')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='menu_items/', blank=True, null=True)
    calories = models.IntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    location = models.CharField(max_length=200, blank=True, default='')
    dietary_tags = models.ManyToManyField(DietaryPreference, blank=True)
    slug = models.SlugField(max_length=250, blank=True, null=True, unique=True)
    full_description = models.TextField(blank=True, default='')
    chef = models.CharField(max_length=100, blank=True, default='')
    prep_time = models.CharField(max_length=50, blank=True, default='')
    serving_size = models.CharField(max_length=50, blank=True, default='')
    ingredients = models.TextField(blank=True, default='')
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    reviews = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            import uuid
            self.slug = f"{slugify(self.name)}-{str(uuid.uuid4())[:8]}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Supplier(UUIDModel, TimeStampedModel):
    name = models.CharField(max_length=200)
    region = models.CharField(max_length=200)
    farm_name = models.CharField(max_length=200, blank=True)
    certifications = models.TextField(blank=True)
    contact_email = models.EmailField(blank=True)

    def __str__(self):
        return self.name

class Ingredient(UUIDModel, TimeStampedModel):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    current_stock = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    unit = models.CharField(max_length=50)
    reorder_point = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)

    def __str__(self):
        return self.name

class TraceabilityRecord(UUIDModel, TimeStampedModel):
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE, related_name='traceability_records')
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='traceability_records')
    harvest_date = models.DateField(null=True, blank=True)
    batch_number = models.CharField(max_length=100)
    origin_location = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.ingredient.name} from {self.supplier.name} - Batch {self.batch_number}"
