from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import auth, cars, reservations

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Car Rental API",
    description="A FastAPI application for car rental management with authentication and reservations",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(cars.router)
app.include_router(reservations.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to Car Rental API",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
