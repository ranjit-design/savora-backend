from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PaymentIntentRecordViewSet
from .webhooks import stripe_webhook

router = DefaultRouter()
router.register(r'intents', PaymentIntentRecordViewSet)

urlpatterns = [
    path('webhook/', stripe_webhook, name='stripe_webhook'),
    path('', include(router.urls)),
]
