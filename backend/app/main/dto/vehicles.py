from flask_restx import Namespace 
class VehicleDTO: 
    api = Namespace("vehicles", description="Vehicle operations")