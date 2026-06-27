

# Register your models here.
from django.contrib import admin
from .models import Table, Booking


@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "table_number",
        "capacity",
        "is_active",
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "booking_date",
        "booking_time",
        "number_of_guests",
        "status",
    )

    list_filter = (
        "status",
        "booking_date",
    )