from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from .views import CustomerProfileViewSet, DietaryPreferenceViewSet, CustomTokenObtainPairView, UserRegistrationView, FavoriteRestaurantViewSet, CustomUserViewSet

router = DefaultRouter()
router.register(r'profiles', CustomerProfileViewSet)
router.register(r'dietary-preferences', DietaryPreferenceViewSet)
router.register(r'favorites', FavoriteRestaurantViewSet, basename='favorite-restaurant')
router.register(r'users', CustomUserViewSet, basename='users')

urlpatterns = [
    path('register/', UserRegistrationView.as_view(), name='user_register'),
    path('token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('', include(router.urls)),
]
