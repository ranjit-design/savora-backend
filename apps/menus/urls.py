from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SeasonalMenuViewSet, CategoryViewSet, MenuItemViewSet

router = DefaultRouter()
router.register(r'seasonal', SeasonalMenuViewSet, basename='seasonalmenu')
router.register(r'categories', CategoryViewSet)
router.register(r'items', MenuItemViewSet, basename='menuitem')

urlpatterns = [
    path('', include(router.urls)),
]
