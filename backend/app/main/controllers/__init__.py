from flask import Blueprint
from flask_restx import Api
from app.main.controllers.users import user_endpoint
from app.main.controllers.auth import auth_endpoint
from app.main.controllers.vehicles import vehicle_endpoint
from app.main.controllers.rides import ride_endpoint
from app.main.controllers.bookings import booking_endpoint


blueprint=Blueprint('api',__name__) 
api=Api(blueprint,title='apis',version='1.0',description='Web APIs')

api.add_namespace(user_endpoint)
api.add_namespace(auth_endpoint)
api.add_namespace(vehicle_endpoint)
api.add_namespace(ride_endpoint)
api.add_namespace(booking_endpoint)