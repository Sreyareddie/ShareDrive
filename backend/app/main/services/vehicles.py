from datetime import datetime, timezone
from manage import db
from app.main.models.vehicles import Vehicle
from app.main.models.users import User


def create_vehicle(driver_id, data):
    driver = User.query.filter_by(id=driver_id, is_deleted=False).first()
    if not driver:
        return {"error": "Driver not found"}, 404
    try:
        vehicle = Vehicle(
            user_id=driver_id,
            model=data.get('model'),
            license_plate=data.get('license_plate'),
            capacity=data.get('capacity'),
            created_at=datetime.now(timezone.utc)
        )
        db.session.add(vehicle)
        db.session.commit()
        return {"message": "Vehicle added successfully", "vehicle": vehicle.to_dict()}, 201
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500


def get_all_vehicles():
    vehicles = Vehicle.query.filter_by(is_deleted=False).all()
    return [v.to_dict() for v in vehicles], 200


def get_vehicle_by_id(vehicle_id):
    vehicle = Vehicle.query.filter_by(id=vehicle_id, is_deleted=False).first()
    if not vehicle:
        return {"error": "Vehicle not found"}, 404
    return vehicle.to_dict(), 200


def get_vehicles_by_user(current_user_id):
    vehicles = Vehicle.query.filter_by(user_id=current_user_id, is_deleted=False).all()
    return [v.to_dict() for v in vehicles], 200


def update_vehicle(vehicle_id, driver_id, data):
    vehicle = Vehicle.query.filter_by(id=vehicle_id, user_id=driver_id, is_deleted=False).first()
    if not vehicle:
        return {"error": "Vehicle not found or not owned by driver"}, 404
    try:
        if 'model' in data:
            vehicle.model = data['model']
        if 'license_plate' in data:
            vehicle.license_plate = data['license_plate']
        if 'capacity' in data:
            vehicle.capacity = data['capacity']
        db.session.commit()
        return {"message": "Vehicle updated successfully", "vehicle": vehicle.to_dict()}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500


def delete_vehicle(vehicle_id, driver_id):
    vehicle = Vehicle.query.filter_by(id=vehicle_id, user_id=driver_id, is_deleted=False).first()
    if not vehicle:
        return {"error": "Vehicle not found or not owned by driver"}, 404
    try:
        vehicle.is_deleted = True
        db.session.commit()
        return {"message": "Vehicle soft deleted successfully"}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500
