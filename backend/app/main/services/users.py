from datetime import datetime, timezone
from io import BytesIO
from flask import send_file
from app.main.models.users import User
from manage import db, bcrypt


def register_user(data):
    required_fields = ['full_name', 'email', 'password']
    missing_fields = [field for field in required_fields if not data.get(field)]
    if missing_fields:
        return {"error": f"Missing required fields: {', '.join(missing_fields)}"}, 400

    if User.query.filter_by(email=data['email']).first():
        return {"error": "Email already registered."}, 400

    try:
        hashed_password = bcrypt.generate_password_hash(data['password']).decode('utf-8')
        new_user = User(
            full_name=data['full_name'],
            email=data['email'],
            password=hashed_password,
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc)
        )
        db.session.add(new_user)
        db.session.commit()
        return {"success": True, "message": "User registered successfully.", "user_id": new_user.id}, 201
    except Exception as e:
        db.session.rollback()
        return {"error": f"Registration failed: {str(e)}"}, 500


def get_user_by_id(user_id):
    user = User.query.get(user_id)
    if not user:
        return {"error": "User not found"}, 404
    return user.to_dict(), 200


def update_user(current_user_id, user_id, data, files):
    if current_user_id != user_id:
        return {"error": "Unauthorized. You can only update your own profile."}, 403

    user = User.query.get(user_id)
    if not user:
        return {"error": "User not found."}, 404

    try:
        if 'full_name' in data:
            user.full_name = data['full_name']

        if 'profile_picture' in files:
            user.profile_picture = files['profile_picture'].read()

        user.updated_at = datetime.now(timezone.utc)
        db.session.commit()
        return {"message": "Profile updated successfully."}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": "Failed to update profile"}, 500


def soft_delete_user(current_user_id, target_user_id, current_user_role):
    user = User.query.get(target_user_id)
    if not user:
        return {"message": "User not found or already deleted"}, 404

    if current_user_id == target_user_id:
        try:
            user.is_deleted = True
            db.session.commit()
            message = "Your account has been deleted"
            return {"message": message}, 200
        except Exception as e:
            db.session.rollback()
            return {"error": "Failed to delete user"}, 500
    else:
        return {"message": "Unauthorized to delete this user"}, 403

def change_password(user_id, current_password, new_password):
    user = User.query.get(user_id)
    if not user or getattr(user, 'is_deleted', False):
        return {"success": False, "message": "User not found."}, 404

    if not bcrypt.check_password_hash(user.password, current_password):
        return {"success": False, "message": "Current password is incorrect."}, 400

    user.password = bcrypt.generate_password_hash(new_password).decode('utf-8')
    user.updated_at = datetime.now(timezone.utc)
    db.session.commit()
    return {"success": True, "message": "Password changed successfully."}, 200
