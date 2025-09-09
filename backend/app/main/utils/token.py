from datetime import timedelta
from flask_jwt_extended import (
    create_access_token,
    decode_token
    )

def generate_token(user):
    expires = timedelta(days=1)
    try:
        user_id = str(user.id)
        token = create_access_token(
            identity=user_id,
            expires_delta=expires,
        )
        return token
    except Exception as e:
        return {"error": "Token generation failed", "message": str(e)}, 500

def generate_password_reset_token(user_id):
    expires = timedelta(minutes=15)
    additional_claims = {"purpose": "password_reset"}
    reset_token = create_access_token(
        identity=str(user_id),
        expires_delta=expires,
        additional_claims=additional_claims
    )
    return reset_token

def verify_password_reset_token(token):
    try:
        decoded = decode_token(token)
        if decoded.get("purpose") != "password_reset":
            return False, {"error": "Invalid token purpose."}, 400
        user_id = decoded["sub"]  
        return True, user_id
    except Exception as e:
        return False, {"error": f"Invalid or expired token: {str(e)}"}, 400
