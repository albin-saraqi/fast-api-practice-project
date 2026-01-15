# Quick Start Guide

Get your Car Rental API up and running in 3 simple steps!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Initialize Database

```bash
python init_db.py
```

This creates:
- **Admin user**: username: `admin`, password: `admin123`
- **Regular user**: username: `user`, password: `user123`
- **5 sample cars** ready to be reserved

## Step 3: Start the Server

```bash
python run.py
```

## 🎉 That's it! Your API is running!

- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

## Try It Out (Using Swagger UI)

1. Open http://localhost:8000/docs in your browser
2. Click on `POST /auth/login`
3. Click "Try it out"
4. Use these credentials:
   - **Username**: `user`
   - **Password**: `user123`
5. Click "Execute"
6. Copy the `access_token` from the response
7. Click the "Authorize" button at the top
8. Paste the token in this format: `Bearer YOUR_TOKEN_HERE`
9. Click "Authorize"
10. Now you can test all endpoints!

## Common Operations

### View Available Cars
- Navigate to `GET /cars/`
- Set `available_only` to `true`
- Click "Execute"

### Make a Reservation
- Navigate to `POST /reservations/`
- Click "Try it out"
- Enter:
  ```json
  {
    "car_id": 1,
    "start_date": "2026-02-01T10:00:00",
    "end_date": "2026-02-05T10:00:00"
  }
  ```
- Click "Execute"

### View Your Reservations
- Navigate to `GET /reservations/`
- Click "Execute"

## Admin Operations

To test admin features, login with:
- **Username**: `admin`
- **Password**: `admin123`

Admins can:
- Create new cars (`POST /cars/`)
- Update cars (`PUT /cars/{car_id}`)
- Delete cars (`DELETE /cars/{car_id}`)
- View all reservations (`GET /reservations/all`)

## Need Help?

Check the full documentation in [README.md](README.md)
