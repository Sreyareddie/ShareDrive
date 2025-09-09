from flask_restx import Namespace 
class AuthDTO: 
    api = Namespace("auth", description="Authentication operations")