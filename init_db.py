"""
Initialize database with sample data
Run this script to create an admin user and sample cars
"""
from app.database import SessionLocal, engine, Base
from app.models import User, Car
from app.auth import get_password_hash
from datetime import datetime


def init_db():
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Check if admin user exists
        admin = db.query(User).filter(User.username == "admin").first()
        if not admin:
            # Create admin user
            admin = User(
                email="admin@example.com",
                username="admin",
                hashed_password=get_password_hash("admin123"),
                is_active=True,
                is_admin=True
            )
            db.add(admin)
            print("✓ Admin user created (username: admin, password: admin123)")
        
        # Check if regular user exists
        user = db.query(User).filter(User.username == "user").first()
        if not user:
            # Create regular user
            user = User(
                email="user@example.com",
                username="user",
                hashed_password=get_password_hash("user123"),
                is_active=True,
                is_admin=False
            )
            db.add(user)
            print("✓ Regular user created (username: user, password: user123)")
        
        # Check if cars exist
        car_count = db.query(Car).count()
        if car_count == 0:
            # Create sample cars
            cars = [
                Car(
                    brand="Toyota",
                    model="Camry",
                    year=2023,
                    price_per_day=50.0,
                    description="Comfortable sedan, perfect for business trips",
                    is_available=True
                ),
                Car(
                    brand="Honda",
                    model="Civic",
                    year=2023,
                    price_per_day=45.0,
                    description="Compact and fuel-efficient",
                    is_available=True
                ),
                Car(
                    brand="Tesla",
                    model="Model 3",
                    year=2024,
                    price_per_day=120.0,
                    description="Electric luxury sedan with autopilot",
                    is_available=True
                ),
                Car(
                    brand="BMW",
                    model="X5",
                    year=2023,
                    price_per_day=150.0,
                    description="Luxury SUV with premium features",
                    is_available=True
                ),
                Car(
                    brand="Ford",
                    model="Mustang",
                    year=2023,
                    price_per_day=100.0,
                    description="Sports car for an exciting drive",
                    is_available=True
                ),
            ]
            db.add_all(cars)
            print(f"✓ {len(cars)} sample cars created")
        
        db.commit()
        print("\n✓ Database initialized successfully!")
        print("\nYou can now start the server with: python run.py")
        print("Or use: uvicorn app.main:app --reload")
        
    except Exception as e:
        print(f"Error initializing database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
