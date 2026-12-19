from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from apps.core.models import Restaurant
from apps.accounts.models import CustomUser
from apps.reservations.models import Reservation
from apps.core.permissions import IsAdmin, IsRestaurantOwner, IsCustomer
from django.utils import timezone
from datetime import timedelta

class AdminDashboardView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsAdmin]

    def get(self, request):
        total_users = CustomUser.objects.count()
        active_restaurants = Restaurant.objects.filter(is_active=True).count()
        
        from apps.orders.models import Order
        from django.db.models import Sum
        from django.contrib.humanize.templatetags.humanize import naturaltime

        # Calculate platform revenue from all completed orders
        completed_orders = Order.objects.filter(status='COMPLETED')
        platform_revenue = completed_orders.aggregate(Sum('total_amount'))['total_amount__sum'] or 0

        # Fetch recent activity (recent orders and users)
        recent_orders = Order.objects.all().order_by('-created_at')[:3]
        recent_users = CustomUser.objects.all().order_by('-date_joined')[:2]

        recent_activity = []
        for order in recent_orders:
            recent_activity.append({
                "id": f"#ORD-{order.id.hex[:4].upper()}",
                "entity": order.restaurant.name if order.restaurant else 'Platform Order',
                "action": f"Order {order.status}",
                "amount": f"${order.total_amount}",
                "status": "completed" if order.status == 'COMPLETED' else "pending",
                "time": naturaltime(order.created_at),
                "created_at": order.created_at
            })
        for u in recent_users:
            recent_activity.append({
                "id": f"#USR-{u.id.hex[:4].upper()}",
                "entity": u.get_full_name() or u.email,
                "action": "New User Registration",
                "amount": "-",
                "status": "completed",
                "time": naturaltime(u.date_joined),
                "created_at": u.date_joined
            })

        recent_activity.sort(key=lambda x: x['created_at'], reverse=True)
        recent_activity = recent_activity[:4]
        for item in recent_activity:
            item.pop('created_at', None)

        return Response({
            "metrics": {
                "active_restaurants": active_restaurants,
                "platform_revenue": platform_revenue,
                "total_users": total_users
            },
            "recent_activity": recent_activity
        })

class OwnerDashboardView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsRestaurantOwner]

    def get(self, request):
        # Find the owner's primary restaurant
        restaurant = Restaurant.objects.filter(owner=request.user).first()
        
        if not restaurant:
            return Response({"error": "No restaurant associated with this owner."}, status=404)

        today = timezone.now().date()
        
        # Calculate pending reservations for tonight
        pending_reservations = Reservation.objects.filter(
            restaurant=restaurant,
            status='PENDING',
            reservation_datetime__date=today
        ).count()

        from apps.orders.models import Order
        
        # Real orders for today
        todays_orders_qs = Order.objects.filter(
            restaurant=restaurant,
            created_at__date=today
        )
        todays_orders = todays_orders_qs.count()
        revenue = sum(order.total_amount for order in todays_orders_qs)

        # Real recent orders
        recent_orders_qs = Order.objects.filter(restaurant=restaurant).order_by('-created_at')[:4]
        
        from django.contrib.humanize.templatetags.humanize import naturaltime
        recent_orders = [
            { 
                "id": f"#ORD-{order.id.hex[:4].upper()}", 
                "customer": order.customer_name, 
                "items": order.items.count(), 
                "total": f"${order.total_amount}", 
                "status": order.status.lower(), 
                "time": naturaltime(order.created_at)
            } for order in recent_orders_qs
        ]

        return Response({
            "restaurant_name": restaurant.name,
            "metrics": {
                "todays_orders": todays_orders,
                "revenue": revenue,
                "pending_reservations": pending_reservations
            },
            "recent_orders": recent_orders
        })

class CustomerDashboardView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsCustomer]

    def get(self, request):
        profile = getattr(request.user, 'profile', None)
        loyalty_points = profile.loyalty_points if profile else 0
        
        # Upcoming bookings
        upcoming_bookings = Reservation.objects.filter(
            customer=profile,
            reservation_datetime__gte=timezone.now(),
            status__in=['PENDING', 'CONFIRMED']
        ).count() if profile else 0

        from apps.orders.models import Order
        from django.contrib.humanize.templatetags.humanize import naturaltime
        
        # Recent Orders Count (last 30 days)
        thirty_days_ago = timezone.now() - timedelta(days=30)
        recent_orders_count = Order.objects.filter(
            customer=request.user,
            created_at__gte=thirty_days_ago
        ).count()

        recent_orders_qs = Order.objects.filter(customer=request.user).order_by('-created_at')[:4]
        recent_reservations_qs = Reservation.objects.filter(customer=profile).order_by('-created_at')[:4] if profile else []

        recent_activity = []
        for order in recent_orders_qs:
            recent_activity.append({
                "id": f"#ORD-{order.id.hex[:4].upper()}",
                "entity": order.restaurant.name if order.restaurant else 'Savora Delivery',
                "action": f"{order.items.count()} items ordered",
                "amount": f"${order.total_amount}",
                "status": order.status.lower(),
                "time": naturaltime(order.created_at),
                "created_at": order.created_at
            })

        for res in recent_reservations_qs:
            recent_activity.append({
                "id": f"#RES-{res.id.hex[:4].upper()}",
                "entity": res.restaurant.name if res.restaurant else 'Savora Dining',
                "action": f"Table for {res.party_size}",
                "amount": "-",
                "status": res.status.lower(),
                "time": naturaltime(res.created_at),
                "created_at": res.created_at
            })

        # Sort combined activity by created_at descending and take top 4
        recent_activity.sort(key=lambda x: x['created_at'], reverse=True)
        recent_activity = recent_activity[:4]
        
        # Remove created_at from final output
        for item in recent_activity:
            item.pop('created_at', None)

        return Response({
            "metrics": {
                "loyalty_points": loyalty_points,
                "recent_orders_count": recent_orders_count,
                "upcoming_bookings": upcoming_bookings
            },
            "recent_activity": recent_activity
        })
