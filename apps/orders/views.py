from rest_framework import generics, permissions, status as drf_status
from rest_framework.response import Response
from .models import Order
from .serializers import OrderSerializer, OrderStatusUpdateSerializer
from apps.core.models import Restaurant

class OrderListCreateView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.AllowAny] # Allow guests to order for now

    def get_queryset(self):
        user = self.request.user
        if not user.is_authenticated:
            return Order.objects.none()
        if hasattr(user, 'role') and (user.role == 'ADMIN' or user.is_staff):
            return Order.objects.all().order_by('-created_at')
        if hasattr(user, 'role') and user.role == 'RESTAURANT_OWNER':
            restaurant = Restaurant.objects.filter(owner=user).first()
            if restaurant:
                return Order.objects.filter(restaurant=restaurant).order_by('-created_at')
            return Order.objects.none()
        return Order.objects.filter(customer=user).order_by('-created_at')

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        
        # Optionally assign to a default restaurant if not provided
        restaurant = serializer.validated_data.get('restaurant')
        if not restaurant:
            # Fallback to the first active restaurant for the demo
            restaurant = Restaurant.objects.filter(is_active=True).first()

        serializer.save(customer=user, restaurant=restaurant)


class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.AllowAny]
    queryset = Order.objects.all()

class OrderStatusUpdateView(generics.UpdateAPIView):
    serializer_class = OrderStatusUpdateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if not user.is_authenticated:
            return Order.objects.none()
        if hasattr(user, 'role') and (user.role == 'ADMIN' or user.is_staff):
            return Order.objects.all()
        if hasattr(user, 'role') and user.role == 'RESTAURANT_OWNER':
            restaurant = Restaurant.objects.filter(owner=user).first()
            if restaurant:
                return Order.objects.filter(restaurant=restaurant)
        return Order.objects.none()

    def update(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return super().update(request, *args, **kwargs)
