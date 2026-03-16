from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.contrib.auth.models import User
from .serializers import RegisterSerializer, RoomSerializer, BookingSerializer
from .filters import RoomFilter
from .models import Room, Booking


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class RoomListView(generics.ListAPIView):
    serializer_class = RoomSerializer
    filterset_class = RoomFilter
    permission_classes = [permissions.AllowAny]
    ordering_fields = ["price_per_day", "capacity"]

    def get_queryset(self):
        queryset = Room.objects.all()
        date_from = self.request.query_params.get("date_from")
        date_to = self.request.query_params.get("date_to")

        if date_from and date_to:
            booked_rooms = Booking.objects.filter(
                status=Booking.Status.ACTIVE,
                date_from__lt=date_to,
                date_to__gt=date_from,
            ).values_list("room_id", flat=True)

            queryset = queryset.exclude(id__in=booked_rooms)

        return queryset


class BookingCreateView(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BookingListView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Booking.objects.all()
        return Booking.objects.filter(user=user)


class BookingCancelView(generics.UpdateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ["patch"]

    def patch(self, request, *args, **kwargs):
        booking = self.get_object()

        if request.user != booking.user and not request.user.is_superuser:
            return Response(
                {"detail": "You do not have rights to cancel booking!"},
                status=status.HTTP_403_FORBIDDEN,
            )

        booking.status = Booking.Status.CANCELLED
        booking.save()
        return Response(BookingSerializer(booking).data, status=status.HTTP_200_OK)
