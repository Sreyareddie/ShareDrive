from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask_restx import Resource
from app.main.dto.vehicles import VehicleDTO
from app.main.services.vehicles import (
    create_vehicle, get_all_vehicles, get_vehicle_by_id, get_vehicles_by_user,
    update_vehicle, delete_vehicle
)

vehicle_endpoint = VehicleDTO.api


@vehicle_endpoint.route("")
class AllVehicles(Resource):
    @jwt_required()
    def get(self):
        return get_all_vehicles()

    @jwt_required()
    def post(self):
        driver_id = int(get_jwt_identity())
        data = request.json
        return create_vehicle(driver_id, data)


@vehicle_endpoint.route("/<int:vehicle_id>")
class VehicleById(Resource):
    @jwt_required()
    def get(self, vehicle_id):
        return get_vehicle_by_id(vehicle_id)

    @jwt_required()
    def patch(self, vehicle_id):
        driver_id = int(get_jwt_identity())
        data = request.json
        return update_vehicle(vehicle_id, driver_id, data)

    @jwt_required()
    def delete(self, vehicle_id):
        driver_id = int(get_jwt_identity())
        return delete_vehicle(vehicle_id, driver_id)


@vehicle_endpoint.route("/my-vehicles")
class VehicleByUser(Resource):
    @jwt_required()
    def get(self):
        current_user_id = get_jwt_identity()  
        return get_vehicles_by_user(current_user_id)
