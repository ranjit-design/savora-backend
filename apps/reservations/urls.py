from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DiningTableViewSet, ReservationViewSet, EventInquiryViewSet

router = DefaultRouter()
router.register(r'tables', DiningTableViewSet)
router.register(r'inquiries', EventInquiryViewSet, basename='inquiries')
router.register(r'', ReservationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
