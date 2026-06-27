# Create your models here.

from django.db import models
from django.conf import settings

class Table(models.Model):
    table_number = models.CharField(
        max_length=10,
        unique=True
    )
    capacity = models.PositiveIntegerField()

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.table_number


class Booking(models.Model):

    STATUS_CHOICES = (
        ("PENDING", "Pending"),
        ("CONFIRMED", "Confirmed"),
        ("WAITLISTED", "Waitlisted"),
        ("CANCELLED", "Cancelled"),
        ("COMPLETED", "Completed"),
        
    )

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings"
    )

    tables = models.ManyToManyField(
        Table,
        related_name="bookings"
    )

    booking_date = models.DateField()

    booking_time = models.TimeField()

    number_of_guests = models.PositiveIntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.customer.username} - {self.table.table_number}"