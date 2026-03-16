import pytest
from rest_framework.test import APIClient
from django.contrib.auth.models import User
from .models import Room


@pytest.fixture
def client() -> APIClient:
    return APIClient()


@pytest.fixture
def user(db) -> User:
    return User.objects.create_user(
        username="testuser", password="testpass123", email="test@test.com"
    )


@pytest.fixture
def room(db) -> Room:
    return Room.objects.create(name="Room 101", price_per_day=100.00, capacity=2)


@pytest.mark.django_db
def test_register(client: APIClient) -> None:
    response = client.post(
        "/api/auth/register/",
        {"username": "newuser", "password": "newpass123", "email": "new@test.com"},
        format="json",
    )
    assert response.status_code == 201


@pytest.mark.django_db
def test_login(client: APIClient, user: User) -> None:
    response = client.post(
        "/api/auth/token/",
        {"username": "testuser", "password": "testpass123"},
        format="json",
    )
    assert response.status_code == 200
    assert "access" in response.data


@pytest.mark.django_db
def test_list_rooms(client: APIClient, room: Room) -> None:
    response = client.get("/api/rooms/")
    assert response.status_code == 200
    assert len(response.data) == 1


@pytest.mark.django_db
def test_filter_by_price(client: APIClient, room: Room) -> None:
    response = client.get("/api/rooms/?min_price=50&max_price=150")
    assert response.status_code == 200
    assert len(response.data) == 1


@pytest.mark.django_db
def test_filter_by_capacity(client: APIClient, room: Room) -> None:
    response = client.get("/api/rooms/?min_capacity=2")
    assert response.status_code == 200
    assert len(response.data) == 1


@pytest.mark.django_db
def test_available_rooms_by_date(client: APIClient, room: Room) -> None:
    response = client.get("/api/rooms/?date_from=2024-06-01&date_to=2024-06-05")
    assert response.status_code == 200
    assert len(response.data) == 1
