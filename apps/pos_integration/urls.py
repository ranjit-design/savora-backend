from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import POSSyncLogViewSet, POSMappingViewSet

router = DefaultRouter()
router.register(r'logs', POSSyncLogViewSet)
router.register(r'mappings', POSMappingViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
