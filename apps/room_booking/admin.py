from django.contrib import admin
from .models import Room, Booking


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ["name", "price_per_day", "capacity"]
    search_fields = ["name"]
    ordering = ["name"]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ["room", "user", "date_from", "date_to", "status", "created_at"]
    list_filter = ["status"]
    search_fields = ["room__name", "user__username"]
    ordering = ["-created_at"]
