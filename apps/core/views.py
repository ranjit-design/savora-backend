from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from apps.core.permissions import IsAdminOrOwnerOrReadOnly
from .models import Restaurant
from .serializers import RestaurantSerializer

class RestaurantViewSet(viewsets.ModelViewSet):
    queryset = Restaurant.objects.filter(is_active=True)
    serializer_class = RestaurantSerializer
    permission_classes = [IsAdminOrOwnerOrReadOnly]

    @action(detail=False, methods=['GET', 'PATCH'])
    def my_restaurant(self, request):
        if not request.user.is_authenticated or request.user.role != 'RESTAURANT_OWNER':
            return Response({'detail': 'Not authorized'}, status=status.HTTP_403_FORBIDDEN)
            
        restaurant = Restaurant.objects.filter(owner=request.user).first()
        if not restaurant:
            restaurant = Restaurant.objects.create(
                owner=request.user, 
                name=f"{request.user.name or 'My'} Restaurant",
                address="Update your address",
                is_active=True
            )
            
        if request.method == 'PATCH':
            serializer = self.get_serializer(restaurant, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data)
            
        serializer = self.get_serializer(restaurant)
        return Response(serializer.data)
