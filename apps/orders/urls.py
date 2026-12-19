from django.urls import path
from .views import OrderListCreateView, OrderDetailView, OrderStatusUpdateView

app_name = 'orders'

urlpatterns = [
    path('<uuid:pk>/status/', OrderStatusUpdateView.as_view(), name='order-status-update'),
    path('<uuid:pk>/', OrderDetailView.as_view(), name='order-detail'),
    path('', OrderListCreateView.as_view(), name='order-list-create'),
]
