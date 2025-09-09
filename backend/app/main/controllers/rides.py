from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask_restx import Resource
from app.main.dto.rides import RideDTO
from app.main.services.rides import (
    create_ride, get_active_rides, get_ride_by_id, get_rides_by_user,
    update_ride, delete_ride
)

ride_endpoint = RideDTO.api


@ride_endpoint.route("")
class AllRides(Resource):
    @jwt_required()
    def post(self):
        driver_id = int(get_jwt_identity())
        data = request.json
        return create_ride(data, driver_id)


@ride_endpoint.route("/<int:ride_id>")
class RideById(Resource):
    @jwt_required()
    def get(self, ride_id):
        return get_ride_by_id(ride_id)

    @jwt_required()
    def patch(self, ride_id):
        driver_id = int(get_jwt_identity())
        data = request.json
        return update_ride(ride_id, driver_id, data)

    @jwt_required()
    def delete(self, ride_id):
        driver_id = int(get_jwt_identity())
        return delete_ride(ride_id, driver_id)
    
@ride_endpoint.route("/my-rides")
class MyRides(Resource):
    @jwt_required()
    def get(self):
        current_user_id = int(get_jwt_identity())
        return get_rides_by_user(current_user_id)
    

@ride_endpoint.route("/active")
class ActiveRides(Resource):
    @jwt_required()
    def get(self):
        return get_active_rides()


