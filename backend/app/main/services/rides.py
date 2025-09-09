from datetime import datetime, timezone
from manage import db
from app.main.models.rides import Ride
from app.main.models.vehicles import Vehicle
from app.main.models.users import User


def create_ride(data, driver_id):
    required_fields = ['source', 'destination', 'departure_time', 'available_seats', 'cost_per_seat']
    missing_fields = [f for f in required_fields if f not in data]
    if missing_fields:
        return {"error": f"Missing required fields: {', '.join(missing_fields)}"}, 400

    driver = User.query.filter_by(id=driver_id, is_deleted=False).first()
    if not driver:
        return {"error": "Driver not found"}, 404

    vehicle = None
    if 'vehicle_id' in data:
        vehicle = Vehicle.query.filter_by(id=data['vehicle_id'], user_id=driver_id).first()
        if not vehicle:
            return {"error": "Vehicle not found or does not belong to driver"}, 404
    if vehicle and int(data['available_seats']) > vehicle.capacity:
        return {"error": f"Available seats cannot exceed vehicle capacity ({vehicle.capacity})"}, 400

    try:
        ride = Ride(
            driver_id=driver.id,
            vehicle_id=vehicle.id if vehicle else None,
            source=data['source'],
            destination=data['destination'],
            departure_time=datetime.fromisoformat(data['departure_time']),
            available_seats=int(data['available_seats']),
            cost_per_seat=float(data['cost_per_seat']),
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc)
        )
        db.session.add(ride)
        db.session.commit()
        return {"message": "Ride created successfully", "ride": ride.to_dict()}, 201
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500


def get_ride_by_id(ride_id):
    ride = Ride.query.filter_by(id=ride_id, is_deleted=False).first()
    if not ride:
        return {"error": "Ride not found"}, 404
    return ride.to_dict(include_relationships=True), 200

def get_rides_by_user(current_user_id):
    user = User.query.filter_by(id=current_user_id, is_deleted=False).first()
    if not user:
        return {"error": "User not found"}, 404

    rides = Ride.query.filter_by(driver_id=current_user_id, is_deleted=False).all()
    return [r.to_dict(include_relationships=True) for r in rides], 200

from datetime import datetime, timezone

def get_active_rides():
    now = datetime.now(timezone.utc)
    rides = Ride.query.filter(
        Ride.departure_time >= now,
        Ride.is_deleted == False,
        Ride.available_seats > 0
    ).all()
    return [r.to_dict(include_relationships=True) for r in rides], 200

    

def update_ride(ride_id, driver_id, data):
    ride = Ride.query.filter_by(id=ride_id, is_deleted=False).first()
    if not ride:
        return {"error": "Ride not found"}, 404
    if ride.driver_id != driver_id:
        return {"error": "Unauthorized"}, 403
    try:
        if 'source' in data:
            ride.source = data['source']
        if 'destination' in data:
            ride.destination = data['destination']
        if 'departure_time' in data:
            ride.departure_time = datetime.fromisoformat(data['departure_time'])
        if 'available_seats' in data:
            if ride.vehicle_id:
                vehicle = Vehicle.query.filter_by(id=ride.vehicle_id).first()
                if vehicle and int(data['available_seats']) > vehicle.capacity:
                    return {"error": f"Available seats cannot exceed vehicle capacity ({vehicle.capacity})"}, 400
            ride.available_seats = int(data['available_seats'])

        if 'cost_per_seat' in data:
            ride.cost_per_seat = float(data['cost_per_seat'])
        if 'vehicle_id' in data:
            vehicle = Vehicle.query.filter_by(id=data['vehicle_id'], user_id=driver_id).first()
            if not vehicle:
                return {"error": "Vehicle not found or does not belong to driver"}, 404
            ride.vehicle_id = vehicle.id
        ride.updated_at = datetime.now(timezone.utc)
        db.session.commit()
        return {"message": "Ride updated successfully", "ride": ride.to_dict()}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500


def delete_ride(ride_id, driver_id):
    ride = Ride.query.filter_by(id=ride_id, is_deleted=False).first()
    if not ride:
        return {"error": "Ride not found or already deleted"}, 404
    if ride.driver_id != driver_id:
        return {"error": "Unauthorized"}, 403
    try:
        ride.is_deleted = True
        ride.updated_at = datetime.now(timezone.utc)
        db.session.commit()
        return {"message": "Ride soft deleted successfully"}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500
