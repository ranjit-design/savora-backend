from django.contrib import admin
from .models import SeasonalMenu, Category, MenuItem, Ingredient, Supplier, TraceabilityRecord


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'location', 'category', 'is_active', 'created_at')
    search_fields = ('name', 'location', 'description')
    list_filter = ('is_active', 'category', 'location', 'menu')
    list_editable = ('price', 'location', 'is_active')


admin.site.register(SeasonalMenu)
admin.site.register(Category)
admin.site.register(Ingredient)
admin.site.register(Supplier)
admin.site.register(TraceabilityRecord)

