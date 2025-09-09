from flask_restx import Namespace 
class BookingsDTO: 
    api = Namespace("bookings", description="Bookings operations")