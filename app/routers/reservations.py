from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from datetime import datetime
from app.database import get_db
from app.models import User, Car, Reservation
from app.schemas import ReservationCreate, ReservationResponse, ReservationWithDetails
from app.auth import get_current_active_user, get_current_admin_user

router = APIRouter(prefix="/reservations", tags=["Reservations"])


def check_car_availability(db: Session, car_id: int, start_date: datetime, end_date: datetime, exclude_reservation_id: int = None):
    """Check if a car is available for the given date range"""
    query = db.query(Reservation).filter(
        and_(
            Reservation.car_id == car_id,
            Reservation.is_active == True,
            or_(
                and_(Reservation.start_date <= start_date, Reservation.end_date >= start_date),
                and_(Reservation.start_date <= end_date, Reservation.end_date >= end_date),
                and_(Reservation.start_date >= start_date, Reservation.end_date <= end_date)
            )
        )
    )
    
    if exclude_reservation_id:
        query = query.filter(Reservation.id != exclude_reservation_id)
    
    return query.first() is None


@router.post("/", response_model=ReservationResponse, status_code=status.HTTP_201_CREATED)
def create_reservation(
    reservation: ReservationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new reservation"""
    # Validate dates
    if reservation.start_date >= reservation.end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="End date must be after start date"
        )
    
    if reservation.start_date < datetime.utcnow():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Start date cannot be in the past"
        )
    
    # Check if car exists and is available
    car = db.query(Car).filter(Car.id == reservation.car_id).first()
    if not car:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Car not found"
        )
    
    if not car.is_available:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Car is not available for reservation"
        )
    
    # Check if car is already reserved for the given dates
    if not check_car_availability(db, reservation.car_id, reservation.start_date, reservation.end_date):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Car is already reserved for the selected dates"
        )
    
    # Calculate total price
    days = (reservation.end_date - reservation.start_date).days
    if days == 0:
        days = 1
    total_price = car.price_per_day * days
    
    # Create reservation
    db_reservation = Reservation(
        user_id=current_user.id,
        car_id=reservation.car_id,
        start_date=reservation.start_date,
        end_date=reservation.end_date,
        total_price=total_price
    )
    db.add(db_reservation)
    db.commit()
    db.refresh(db_reservation)
    return db_reservation


@router.get("/", response_model=List[ReservationWithDetails])
def get_reservations(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all reservations for the current user"""
    reservations = db.query(Reservation).filter(
        Reservation.user_id == current_user.id
    ).offset(skip).limit(limit).all()
    return reservations


@router.get("/all", response_model=List[ReservationWithDetails])
def get_all_reservations(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """Get all reservations (Admin only)"""
    reservations = db.query(Reservation).offset(skip).limit(limit).all()
    return reservations


@router.get("/{reservation_id}", response_model=ReservationWithDetails)
def get_reservation(
    reservation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific reservation"""
    reservation = db.query(Reservation).filter(Reservation.id == reservation_id).first()
    if not reservation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reservation not found"
        )
    
    # Check if user owns the reservation or is admin
    if reservation.user_id != current_user.id and not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this reservation"
        )
    
    return reservation


@router.delete("/{reservation_id}", status_code=status.HTTP_204_NO_CONTENT)
def cancel_reservation(
    reservation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Cancel a reservation"""
    reservation = db.query(Reservation).filter(Reservation.id == reservation_id).first()
    if not reservation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reservation not found"
        )
    
    # Check if user owns the reservation or is admin
    if reservation.user_id != current_user.id and not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to cancel this reservation"
        )
    
    # Mark as inactive instead of deleting
    reservation.is_active = False
    db.commit()
    return None
