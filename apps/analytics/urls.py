from django.urls import path
from .views import AdminDashboardView, OwnerDashboardView, CustomerDashboardView

app_name = 'analytics'

urlpatterns = [
    path('dashboard/admin/', AdminDashboardView.as_view(), name='admin_dashboard'),
    path('dashboard/owner/', OwnerDashboardView.as_view(), name='owner_dashboard'),
    path('dashboard/customer/', CustomerDashboardView.as_view(), name='customer_dashboard'),
]
