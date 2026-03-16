from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Room, Booking


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "password", "email"]
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data: dict) -> User:
        user = User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
            email=validated_data.get("email", ""),
        )
        return user


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ["id", "name", "price_per_day", "capacity"]


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ["id", "room", "date_from", "date_to", "status", "created_at"]
        read_only_fields = ["status", "created_at"]

    def validate(self, data: dict) -> dict:
        if data["date_from"] >= data["date_to"]:
            raise serializers.ValidationError("date_from must be before date_to")

        overlapping = Booking.objects.filter(
            room=data["room"],
            status=Booking.Status.ACTIVE,
            date_from__lt=data["date_to"],
            date_to__gt=data["date_from"],
        )
        if overlapping.exists():
            raise serializers.ValidationError("Room is not available for these dates")

        return data
