# Car Rental API

A comprehensive FastAPI application for car rental management with authentication, authorization, and full CRUD operations.

## Features

- 🔐 **Authentication & Authorization**: JWT-based authentication with role-based access control (Admin/User)
- 🚗 **Car Management**: Full CRUD operations for cars (Admin only)
- 📅 **Reservation System**: Users can reserve cars with date conflict checking
- 💾 **Database Integration**: SQLAlchemy ORM with SQLite (easily switchable to PostgreSQL/MySQL)
- 📚 **Auto-generated Documentation**: Interactive API docs with Swagger UI and ReDoc
- ✅ **Input Validation**: Pydantic schemas for request/response validation

## Tech Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **Pydantic**: Data validation using Python type annotations
- **JWT**: JSON Web Tokens for authentication
- **Passlib**: Password hashing library
- **Uvicorn**: ASGI server

## Project Structure

```
fastapi/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection and session
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # Authentication utilities
│   └── routers/
│       ├── __init__.py
│       ├── auth.py          # Authentication endpoints
│       ├── cars.py          # Car CRUD endpoints
│       └── reservations.py  # Reservation endpoints
├── requirements.txt         # Python dependencies
├── run.py                   # Server runner script
├── init_db.py              # Database initialization script
└── README.md               # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd /Users/albinsaraqi/Desktop/fastapi
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the database with sample data**
   ```bash
   python init_db.py
   ```

   This creates:
   - Admin user: `username: admin, password: admin123`
   - Regular user: `username: user, password: user123`
   - 5 sample cars

5. **Run the application**
   ```bash
   python run.py
   ```
   
   Or alternatively:
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Access the application**
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## API Endpoints

### Authentication

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/auth/register` | Register a new user | No |
| POST | `/auth/login` | Login and get access token | No |
| GET | `/auth/me` | Get current user info | Yes |

### Cars

| Method | Endpoint | Description | Auth Required | Admin Only |
|--------|----------|-------------|---------------|------------|
| POST | `/cars/` | Create a new car | Yes | Yes |
| GET | `/cars/` | Get all cars | Yes | No |
| GET | `/cars/{car_id}` | Get specific car | Yes | No |
| PUT | `/cars/{car_id}` | Update a car | Yes | Yes |
| DELETE | `/cars/{car_id}` | Delete a car | Yes | Yes |

### Reservations

| Method | Endpoint | Description | Auth Required | Admin Only |
|--------|----------|-------------|---------------|------------|
| POST | `/reservations/` | Create a reservation | Yes | No |
| GET | `/reservations/` | Get user's reservations | Yes | No |
| GET | `/reservations/all` | Get all reservations | Yes | Yes |
| GET | `/reservations/{id}` | Get specific reservation | Yes | No |
| DELETE | `/reservations/{id}` | Cancel a reservation | Yes | No |

## Usage Examples

### 1. Register a New User

```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "username": "john",
    "password": "john123"
  }'
```

### 2. Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=john&password=john123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. Get All Available Cars

```bash
curl -X GET "http://localhost:8000/cars/?available_only=true" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 4. Create a Car (Admin Only)

```bash
curl -X POST "http://localhost:8000/cars/" \
  -H "Authorization: Bearer YOUR_ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "brand": "Mercedes",
    "model": "C-Class",
    "year": 2024,
    "price_per_day": 130.0,
    "description": "Luxury sedan with advanced features"
  }'
```

### 5. Create a Reservation

```bash
curl -X POST "http://localhost:8000/reservations/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "car_id": 1,
    "start_date": "2026-02-01T10:00:00",
    "end_date": "2026-02-05T10:00:00"
  }'
```

### 6. Get My Reservations

```bash
curl -X GET "http://localhost:8000/reservations/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Using Swagger UI (Recommended)

1. Go to http://localhost:8000/docs
2. Click on "Authorize" button (top right)
3. Login using `/auth/login` endpoint to get your token
4. Enter the token in the format: `Bearer YOUR_TOKEN`
5. Now you can test all endpoints interactively!

## Database Models

### User
- `id`: Integer (Primary Key)
- `email`: String (Unique)
- `username`: String (Unique)
- `hashed_password`: String
- `is_active`: Boolean
- `is_admin`: Boolean
- `created_at`: DateTime

### Car
- `id`: Integer (Primary Key)
- `brand`: String
- `model`: String
- `year`: Integer
- `price_per_day`: Float
- `is_available`: Boolean
- `description`: String (Optional)
- `created_at`: DateTime

### Reservation
- `id`: Integer (Primary Key)
- `user_id`: Integer (Foreign Key)
- `car_id`: Integer (Foreign Key)
- `start_date`: DateTime
- `end_date`: DateTime
- `total_price`: Float
- `is_active`: Boolean
- `created_at`: DateTime

## Configuration

You can customize settings by creating a `.env` file:

```env
DATABASE_URL=sqlite:///./car_rental.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

For production, use a stronger database like PostgreSQL:
```env
DATABASE_URL=postgresql://user:password@localhost/car_rental
```

## Security Features

- ✅ Password hashing with bcrypt
- ✅ JWT token-based authentication
- ✅ Role-based access control (Admin/User)
- ✅ Protected endpoints with OAuth2
- ✅ Input validation with Pydantic
- ✅ SQL injection protection with SQLAlchemy ORM

## Business Logic

- Users cannot reserve cars in the past
- End date must be after start date
- Cars cannot be double-booked for overlapping dates
- Only admins can create, update, or delete cars
- Users can only view and cancel their own reservations
- Admins can view all reservations
- Price is automatically calculated based on days and car's price per day

## Development

To run in development mode with auto-reload:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Testing

You can test the API using:
- Swagger UI: http://localhost:8000/docs
- Postman: Import the OpenAPI schema from http://localhost:8000/openapi.json
- curl commands (examples provided above)

## Future Enhancements

- [ ] Add payment integration
- [ ] Email notifications for reservations
- [ ] Add car images
- [ ] Rating and review system
- [ ] Advanced search and filters
- [ ] Reservation modification
- [ ] Multi-location support

## License

This project is created for educational purposes.

## Support

For issues or questions, please check the API documentation at http://localhost:8000/docs
