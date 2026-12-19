from rest_framework import serializers
from .models import SeasonalMenu, Category, MenuItem, Ingredient, Supplier, TraceabilityRecord
from apps.accounts.serializers import DietaryPreferenceSerializer

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

from apps.core.serializers import RestaurantSerializer

class MenuItemSerializer(serializers.ModelSerializer):
    dietary_tags = DietaryPreferenceSerializer(many=True, read_only=True)
    menu = serializers.PrimaryKeyRelatedField(read_only=True)
    restaurant = RestaurantSerializer(read_only=True)
    
    class Meta:
        model = MenuItem
        fields = '__all__'

class SeasonalMenuSerializer(serializers.ModelSerializer):
    items = MenuItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = SeasonalMenu
        fields = '__all__'
