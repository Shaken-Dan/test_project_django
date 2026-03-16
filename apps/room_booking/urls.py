from django.urls import path
from .views import (
    RegisterView,
    RoomListView,
    BookingListView,
    BookingCreateView,
    BookingCancelView,
)
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="user-register"),
    path("auth/token/", TokenObtainPairView.as_view(), name="token-obtain"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("rooms/", RoomListView.as_view(), name="room-list"),
    path("bookings/", BookingCreateView.as_view(), name="booking-create"),
    path("bookings/my/", BookingListView.as_view(), name="booking-list"),
    path(
        "bookings/<int:pk>/cancel/", BookingCancelView.as_view(), name="booking-cancel"
    ),
]
