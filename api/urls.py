from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MenuItemViewSet, TableViewSet, BookingViewSet
from .views import RegisterAPIView,ProfileAPIView
from .views import OrderViewSet

router = DefaultRouter()

router.register("menu-items",MenuItemViewSet,basename="menu-items")
router.register("tables", TableViewSet, basename="tables")
router.register("bookings", BookingViewSet, basename="bookings")
router.register("orders", OrderViewSet, basename="orders")

urlpatterns = [
    path("", include(router.urls)),
    path("register/",RegisterAPIView.as_view(),name="register"),
    path("profile/", ProfileAPIView.as_view(), name="profile"),
]