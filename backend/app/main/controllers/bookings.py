from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask_restx import Resource
from app.main.dto.bookings import BookingsDTO
from app.main.services.bookings import create_booking, get_bookings_by_ride, get_bookings_by_user

booking_endpoint = BookingsDTO.api


@booking_endpoint.route("")
class AllBookings(Resource):
    @jwt_required()
    def post(self):
        passenger_id = int(get_jwt_identity())
        data = request.json
        ride_id = data.get('ride_id')
        seats_booked = data.get('seats_booked')
        return create_booking(ride_id, passenger_id, seats_booked)


@booking_endpoint.route("/user")
class MyBookings(Resource):
    @jwt_required()
    def get(self):
        current_user_id = int(get_jwt_identity())
        return get_bookings_by_user(current_user_id)

@booking_endpoint.route("/ride/<int:ride_id>")
class RideBookings(Resource):
    @jwt_required()
    def get(self, ride_id):
        return get_bookings_by_ride(ride_id)