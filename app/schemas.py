from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: int
    is_active: bool
    is_admin: bool
    created_at: datetime

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    username: str
    password: str


# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


# Car Schemas
class CarBase(BaseModel):
    brand: str
    model: str
    year: int = Field(gt=1900, lt=2100)
    price_per_day: float = Field(gt=0)
    description: Optional[str] = None


class CarCreate(CarBase):
    pass


class CarUpdate(BaseModel):
    brand: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = Field(None, gt=1900, lt=2100)
    price_per_day: Optional[float] = Field(None, gt=0)
    description: Optional[str] = None
    is_available: Optional[bool] = None


class CarResponse(CarBase):
    id: int
    is_available: bool
    created_at: datetime

    class Config:
        from_attributes = True


# Reservation Schemas
class ReservationBase(BaseModel):
    car_id: int
    start_date: datetime
    end_date: datetime


class ReservationCreate(ReservationBase):
    pass


class ReservationResponse(ReservationBase):
    id: int
    user_id: int
    total_price: float
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class ReservationWithDetails(ReservationResponse):
    car: CarResponse
    user: UserResponse

    class Config:
        from_attributes = True
