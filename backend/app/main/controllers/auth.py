from flask import request
from flask_restx import Resource
from app.main.dto.auth import AuthDTO
from app.main.services.auth import login, forgot_password, reset_password

auth_endpoint = AuthDTO.api

@auth_endpoint.route('/login')
class Login(Resource):
    def post(self):
        data = request.get_json()
        return login(data)


@auth_endpoint.route('/forgot-password')
class ForgotPassword(Resource):
    def post(self):
        data = request.get_json()
        email = data.get('email')
        if not email:
            return {"error": "Email is required."}, 400
        return forgot_password(email)


@auth_endpoint.route('/reset-password')
class ResetPassword(Resource):
    def post(self):
        data = request.get_json()
        token = data.get('token')
        new_password = data.get('new_password')

        if not token or not new_password:
            return {"error": "Token and new_password are required."}, 400

        return reset_password(token, new_password)


