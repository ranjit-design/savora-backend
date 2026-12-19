from rest_framework import viewsets, permissions, filters
from django_filters import rest_framework as django_filters
from .models import SeasonalMenu, Category, MenuItem
from .serializers import SeasonalMenuSerializer, CategorySerializer, MenuItemSerializer
from apps.core.permissions import IsAdminOrOwnerOrReadOnly
from apps.core.models import Restaurant


class MenuItemFilter(django_filters.FilterSet):
    price_min = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    price_max = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    location = django_filters.CharFilter(field_name='location', lookup_expr='icontains')

    class Meta:
        model = MenuItem
        fields = ['menu', 'category', 'is_active', 'location', 'price_min', 'price_max']


class SeasonalMenuViewSet(viewsets.ModelViewSet):
    serializer_class = SeasonalMenuSerializer
    permission_classes = [IsAdminOrOwnerOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        if not user.is_authenticated:
            return SeasonalMenu.objects.filter(is_active=True)
        if user.role == 'RESTAURANT_OWNER':
            return SeasonalMenu.objects.filter(restaurant__owner=user)
        return SeasonalMenu.objects.all()

    def perform_create(self, serializer):
        user = self.request.user
        if user.role == 'RESTAURANT_OWNER':
            restaurant = Restaurant.objects.filter(owner=user).first()
            serializer.save(restaurant=restaurant)
        else:
            serializer.save()


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by('display_order')
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrOwnerOrReadOnly]


class MenuItemViewSet(viewsets.ModelViewSet):
    serializer_class = MenuItemSerializer
    permission_classes = [IsAdminOrOwnerOrReadOnly]
    filter_backends = [django_filters.DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = MenuItemFilter
    search_fields = ['name', 'location', 'description']
    ordering_fields = ['price', 'name', 'created_at']
    lookup_field = 'slug'

    def get_queryset(self):
        user = self.request.user
        if not user.is_authenticated:
            return MenuItem.objects.filter(is_active=True)
        if user.role == 'RESTAURANT_OWNER':
            return MenuItem.objects.filter(restaurant__owner=user)
        return MenuItem.objects.all()

    def perform_create(self, serializer):
        user = self.request.user
        if user.role == 'RESTAURANT_OWNER':
            restaurant = Restaurant.objects.filter(owner=user).first()
            from datetime import date
            menu, _ = SeasonalMenu.objects.get_or_create(
                restaurant=restaurant,
                name='Standard Menu',
                defaults={'start_date': date.today(), 'end_date': date(2099, 12, 31)}
            )
            serializer.save(restaurant=restaurant, menu=menu, is_active=True)
        else:
            serializer.save(is_active=True)
