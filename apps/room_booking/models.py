from django.db import models
from django.contrib.auth.models import User


class Room(models.Model):
    name: str = models.CharField(max_length=100)
    price_per_day: float = models.DecimalField(max_digits=8, decimal_places=2)
    capacity: int = models.IntegerField()

    def __str__(self) -> str:
        return self.name

    class Meta:
        ordering = ["name"]


class Booking(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        CANCELLED = "cancelled", "Cancelled"

    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="bookings")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookings")
    date_from = models.DateField()
    date_to = models.DateField()
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.ACTIVE
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.user} — {self.room} ({self.date_from} to {self.date_to})"

    class Meta:
        ordering = ["-created_at"]
