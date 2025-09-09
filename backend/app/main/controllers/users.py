from flask import request
from flask_jwt_extended import get_jwt, jwt_required, get_jwt_identity
from flask_restx import Resource

from app.main.dto.users import UserDTO
from app.main.services.users import (
    change_password,
    register_user,
    get_user_by_id,
    update_user,
    soft_delete_user
)

user_endpoint = UserDTO.api

@user_endpoint.route("/register")
class Register(Resource):
    def post(self):
        data = request.json
        return register_user(data)




@user_endpoint.route("/<int:user_id>")
class UserById(Resource):
    @jwt_required()
    def get(self, user_id):
        return get_user_by_id(user_id)

    @jwt_required()
    def patch(self, user_id):
        current_user_id = int(get_jwt_identity())
        data = request.form.to_dict()
        files = request.files
        return update_user(current_user_id, user_id, data, files)

    @jwt_required()
    def delete(self, user_id):
        current_user_id = int(get_jwt_identity())
        current_user_role = get_jwt().get("role")
        return soft_delete_user(current_user_id, user_id, current_user_role)



@user_endpoint.route("/change-password")
class ChangePassword(Resource):
    @jwt_required()
    def post(self):
        data = request.get_json()
        current_password = data.get('current_password')
        new_password = data.get('new_password')

        if not current_password or not new_password:
            return {"error": "Current password and new password are required."}, 400

        return change_password(get_jwt_identity(), current_password, new_password)
