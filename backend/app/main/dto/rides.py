from flask_restx import Namespace 
class RideDTO: 
    api = Namespace("rides", description="Ride operations")