# Hotel Room Booking API

A REST API for booking hotel rooms built with Django and Django REST Framework.

## Tech Stack

- Python 3.14
- Django 6.0
- Django REST Framework
- PostgreSQL
- JWT Authentication (SimpleJWT)
- drf-spectacular (Swagger docs)

## Features

- User registration and authentication (JWT)
- Browse rooms without login
- Filter rooms by price and capacity
- Sort rooms by price and capacity
- Search available rooms by date range
- Book a room (auth required)
- Cancel a booking (by user or superuser)
- Admin panel for managing rooms and bookings

## Installation

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd test_project_django
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
```bash
cp .env.example .env
```
Edit `.env` with your PostgreSQL credentials:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=hotel_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```

### 5. Create PostgreSQL database
```bash
createdb hotel_db
```

### 6. Run migrations
```bash
python manage.py migrate
```

### 7. Create superuser
```bash
python manage.py createsuperuser
```

### 8. Run the server
```bash
python manage.py runserver
```

## API Documentation

Swagger UI is available at:
```
http://127.0.0.1:8000/api/docs/
```

## API Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/register/` | No | Register a new user |
| POST | `/api/auth/token/` | No | Login and get JWT token |
| POST | `/api/auth/token/refresh/` | No | Refresh JWT token |
| GET | `/api/rooms/` | No | List all rooms |
| POST | `/api/bookings/` | Yes | Create a booking |
| GET | `/api/bookings/my/` | Yes | View own bookings |
| PATCH | `/api/bookings/{id}/cancel/` | Yes | Cancel a booking |

## Filtering & Sorting Rooms
```
GET /api/rooms/?min_price=50&max_price=200
GET /api/rooms/?min_capacity=2
GET /api/rooms/?ordering=price_per_day
GET /api/rooms/?ordering=-price_per_day
GET /api/rooms/?date_from=2024-06-01&date_to=2024-06-05
```

## Running Tests
```bash
pytest apps/room_booking/tests.py -v
```

## Code Quality
```bash
# Auto format
black .

# Lint
flake8 .
```
## Docker Setup

### Run with Docker

Make sure Docker and Docker Compose are installed, then:
```bash
# Clone the repository
git clone <your-repo-url>
cd test_project_django

# Copy env file
cp .env.example .env

# Build and run
docker compose up --build
```

The app will be available at:
- API: `http://localhost:8000/api/`
- Admin: `http://localhost:8000/admin/`
- Swagger docs: `http://localhost:8000/api/docs/`

### Create superuser in Docker
```bash
docker compose exec web python manage.py createsuperuser
```

### Run tests in Docker
```bash
docker compose exec web pytest apps/room_booking/tests.py -v
```

### Stop containers
```bash
docker compose down
```

### Stop containers and delete database
```bash
docker compose down -v
```