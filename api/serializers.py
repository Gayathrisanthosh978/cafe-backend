from rest_framework import serializers
from menu.models import MenuItem
from bookings.models import Table, Booking
from orders.models import Order, OrderItem
from users.models import User


class MenuItemSerializer(serializers.ModelSerializer):

    class Meta:
        model = MenuItem

        fields = (
            "id",
            "name",
            "description",
            "image",
            "price",
            "category",
            "is_available",
        )

class TableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields = (
            "id",
            "table_number",
            "capacity",
            "is_active",
        )

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = (
            "id",
            "customer",
            "tables",
            "booking_date",
            "booking_time",
            "number_of_guests",
            "status",
            "notes",
        )
        read_only_fields = (
            "customer",
            "status",
        )

    def validate(self, attrs):
        tables = attrs.get("tables")
        booking_date = attrs.get("booking_date")
        booking_time = attrs.get("booking_time")
        number_of_guests = attrs.get("number_of_guests")

        if not tables:
            raise serializers.ValidationError(
                {"tables": "Please select at least one table."}
            )

        total_capacity = sum(table.capacity for table in tables)

        if total_capacity < number_of_guests:
            raise serializers.ValidationError(
                {
                    "number_of_guests": (
                        f"Selected tables can accommodate only "
                        f"{total_capacity} guests."
                    )
                }
            )

        inactive_tables = [
            table.table_number
            for table in tables
            if not table.is_active
        ]

        if inactive_tables:
            raise serializers.ValidationError(
                {
                    "tables": (
                        f"These tables are unavailable: "
                        f"{', '.join(inactive_tables)}"
                    )
                }
            )

        booked_tables = Table.objects.filter(
            bookings__booking_date=booking_date,
            bookings__booking_time=booking_time,
            bookings__status__in=["PENDING", "CONFIRMED"],
            id__in=[table.id for table in tables],
        ).distinct()

        if booked_tables.exists():
            available_tables = Table.objects.filter(
                is_active=True
            ).exclude(
                bookings__booking_date=booking_date,
                bookings__booking_time=booking_time,
                bookings__status__in=["PENDING", "CONFIRMED"],
            )

            raise serializers.ValidationError(
                {
                    "tables": (
                        "Selected table is already booked. "
                        "Please choose another available table."
                    ),
                    "available_tables": [
                        table.table_number
                        for table in available_tables
                    ],
                }
            )

        return attrs

class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True
    )

    class Meta:
        model = User

        fields = (
            "id",
            "username",
            "email",
            "phone_number",
            "password",
        )

    def create(self, validated_data):

        password = validated_data.pop(
            "password"
        )
        user = User(
            **validated_data
        )
        user.set_password(
            password
        )
        user.save()
        return user
    
    def validate_password(self, value):
        if len(value) < 8:
            raise serializers.ValidationError(
                "Password should contain at least 8 characters."
            )

        return value
    
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "email",
            "phone_number",
            "role",
        )

class OrderItemCreateSerializer(serializers.Serializer):
    menu_item = serializers.PrimaryKeyRelatedField(
        queryset=MenuItem.objects.filter(is_available=True)
    )
    quantity = serializers.IntegerField(min_value=1)




class OrderItemSerializer(serializers.ModelSerializer):

    menu_name = serializers.CharField(
        source="menu_item.name",
        read_only=True
    )

    class Meta:
        model = OrderItem

        fields = (
            "id",
            "menu_item",
            "menu_name",
            "quantity",
            "price",
        )


class OrderCreateSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(
        many=True
    )
    class Meta:
        model = Order
        fields = (
            "id",
            "customer",
            "order_type",
            "table",
            "delivery_address",
            "status",
            "total_amount",
            "items",
        )
        read_only_fields = (
            "customer",
            "status",
            "total_amount",
        )

    def validate(self, attrs):
        order_type = attrs.get("order_type")
        table = attrs.get("table")
        delivery_address = attrs.get("delivery_address")

        if order_type == "DINE_IN" and not table:
            raise serializers.ValidationError(
                {"table": "Table is required for dine-in orders."}
            )

        if order_type == "DELIVERY" and not delivery_address:
            raise serializers.ValidationError(
                {"delivery_address": "Delivery address is required for delivery orders."}
            )

        return attrs

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        order = Order.objects.create(**validated_data)

        total = 0

        for item_data in items_data:
            menu_item = item_data["menu_item"]
            quantity = item_data["quantity"]
            price = menu_item.price

            OrderItem.objects.create(
                order=order,
                menu_item=menu_item,
                quantity=quantity,
                price=price,
            )

            total += price * quantity

        order.total_amount = total
        order.save()

        return order
    
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Order
        fields = (
            "id",
            "customer",
            "order_type",
            "table",
            "delivery_address",
            "status",
            "total_amount",
            "items",
        )