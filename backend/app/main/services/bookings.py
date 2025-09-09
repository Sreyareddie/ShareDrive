from datetime import datetime, timezone
from app.main.models.ride_passengers import RidePassenger
from manage import db
from app.main.models.bookings import Booking
from app.main.models.rides import Ride
from app.main.models.users import User


def create_booking(ride_id, passenger_id, seats_booked):
    ride = Ride.query.filter_by(id=ride_id, is_deleted=False).first()
    if not ride:
        return {"error": "Ride not found"}, 404

    passenger = User.query.filter_by(id=passenger_id, is_deleted=False).first()
    if not passenger:
        return {"error": "Passenger not found"}, 404

    if ride.driver_id == passenger_id:
        return {"error": "You cannot book your own ride"}, 403

    if seats_booked > ride.available_seats:
        return {"error": "Not enough seats available"}, 400

    try:
        booking = Booking(
            ride_id=ride_id,
            passenger_id=passenger_id,
            seats_booked=seats_booked,
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc)
        )

        ride.available_seats -= seats_booked

        db.session.add(booking)
        db.session.flush()

        ride_passenger = RidePassenger(
            ride_id=ride_id,
            user_id=passenger_id,
            booking_id=booking.id,
            joined_at=datetime.now(timezone.utc)
        )
        db.session.add(ride_passenger)

        db.session.commit()

        return {
            "message": "Booking created successfully",
            "booking": booking.to_dict()
        }, 201

    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500


    
def get_bookings_by_user(current_user_id):
    user = User.query.filter_by(id=current_user_id, is_deleted=False).first()
    if not user:
        return {"error": "User not found"}, 404
    bookings = Booking.query.filter_by(passenger_id=current_user_id, is_deleted=False).all()
    if not bookings:
        return {"message": "No bookings found for this user"}, 200
    bookings_list = [booking.to_dict() for booking in bookings]
    return {"user_id": user.id, "bookings": bookings_list}, 200



def get_bookings_by_ride(ride_id):
    ride = Ride.query.filter_by(id=ride_id, is_deleted=False).first()
    if not ride:
        return {"error": "Ride not found"}, 404

    bookings = Booking.query.filter_by(ride_id=ride_id, is_deleted=False).all()
    if not bookings:
        return {"message": "No bookings found for this ride"}, 200

    bookings_list = []
    for booking in bookings:
        passenger = User.query.filter_by(id=booking.passenger_id).first()
        total_amount = float(booking.seats_booked * ride.cost_per_seat)  
        bookings_list.append({
            "booking_id": booking.id,
            "passenger_id": booking.passenger_id,
            "user_name": passenger.full_name if passenger else "Unknown",
            "email":passenger.email if passenger else "Unknown",
            "seats_booked": booking.seats_booked,
            "total_amount": total_amount,
            "created_at": booking.created_at.isoformat()
        })

    return {"ride_id": ride.id, "bookings": bookings_list}, 200