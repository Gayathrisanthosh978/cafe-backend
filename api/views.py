from django.shortcuts import render

# Create your views here.
from rest_framework.response import Response
from rest_framework.views import APIView

from menu.models import MenuItem
from .serializers import MenuItemSerializer
from rest_framework.viewsets import ModelViewSet
from bookings.models import Table, Booking
from orders.models import Order
from .serializers import TableSerializer, BookingSerializer,RegisterSerializer,UserProfileSerializer,OrderSerializer, OrderCreateSerializer
from rest_framework.permissions import AllowAny
from rest_framework.generics import CreateAPIView
from rest_framework.decorators import action
from rest_framework.response import Response
from .permissions import IsStaffOrReadOnly
from rest_framework import status



class MenuItemViewSet(ModelViewSet):
    serializer_class = MenuItemSerializer
    permission_classes = [IsStaffOrReadOnly]

    def get_queryset(self):
        queryset = MenuItem.objects.filter(is_available=True)

        category = self.request.query_params.get("category")
        search = self.request.query_params.get("search")
        ordering = self.request.query_params.get("ordering")

        if category:
            queryset = queryset.filter(category=category.upper())

        if search:
            queryset = queryset.filter(name__icontains=search)

        if ordering in ["price", "-price", "name", "-name"]:
            queryset = queryset.order_by(ordering)

        return queryset

class TableViewSet(ModelViewSet):
    queryset = Table.objects.all()
    serializer_class = TableSerializer
    permission_classes = [IsStaffOrReadOnly]


class BookingViewSet(ModelViewSet):
    serializer_class = BookingSerializer

    def get_queryset(self):
        user = self.request.user

        if user.is_staff:
            return Booking.objects.all()

        return Booking.objects.filter(customer=user)

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

    @action(detail=True, methods=["patch"], url_path="update-status")
    def update_status(self, request, pk=None):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only staff can update booking status."},
                status=status.HTTP_403_FORBIDDEN
            )

        booking = self.get_object()
        new_status = request.data.get("status")

        valid_statuses = [
            choice[0] for choice in Booking.STATUS_CHOICES
        ]

        if new_status not in valid_statuses:
            return Response(
                {"status": "Invalid booking status."},
                status=status.HTTP_400_BAD_REQUEST
            )

        booking.status = new_status
        booking.save()

        return Response(BookingSerializer(booking).data)


class RegisterAPIView(CreateAPIView):

    serializer_class = RegisterSerializer

    permission_classes = []


class ProfileAPIView(APIView):
    def get(self, request):
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data)
    

class OrderViewSet(ModelViewSet):
    def get_queryset(self):
        user = self.request.user

        if user.is_staff:
            return Order.objects.all()

        return Order.objects.filter(customer=user)

    def get_serializer_class(self):
        if self.action == "create":
            return OrderCreateSerializer

        return OrderSerializer

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

    @action(detail=True, methods=["patch"], url_path="update-status")
    def update_status(self, request, pk=None):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only staff can update order status."},
                status=status.HTTP_403_FORBIDDEN
            )

        order = self.get_object()
        new_status = request.data.get("status")

        valid_statuses = [
            choice[0] for choice in Order.STATUS_CHOICES
        ]

        if new_status not in valid_statuses:
            return Response(
                {"status": "Invalid order status."},
                status=status.HTTP_400_BAD_REQUEST
            )

        order.status = new_status
        order.save()

        return Response(OrderSerializer(order).data)