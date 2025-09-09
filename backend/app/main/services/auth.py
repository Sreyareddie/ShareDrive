from datetime import datetime, timezone
from flask_jwt_extended import decode_token
from ..utils.token import  generate_password_reset_token, generate_token
from ..models.users import User
from manage import bcrypt,db

from ..utils.email import send_email 

def login(data):
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return {"success": False, "message": "Email and password are required."}, 400

    user = User.query.filter_by(email=email).first()

    if not user:
        return {"success": False, "message": "Invalid credentials."}, 401

    if user.is_deleted:
        return {"success": False, "message": "The account has been deleted."}, 403

    if not bcrypt.check_password_hash(user.password, password):
        return {"success": False, "message": "Invalid credentials."}, 401

    try:
        token = generate_token(user)
    except Exception as e:
        return {"success": False, "message": f"Token generation failed: {str(e)}"}, 500

    return {
        "success": True,
        "message": "Login successful",
        "token": token,
        "user": {
            "id": user.id,
            "email": user.email,
        }
    }, 200




def forgot_password(email):
    user = User.query.filter_by(email=email, is_deleted=False).first()
    if not user:
        return {"error": "User with this email does not exist."}, 404

    reset_token = generate_password_reset_token(user.id)
    reset_url = f"http://localhost:4200/auth/reset-password?token={reset_token}"

    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px;">
        <div style="max-width: 600px; margin: auto; background-color: #ffffff; border-radius: 8px; padding: 30px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
            <h2 style="color: #2c3e50;">Hi {user.first_name},</h2>
            <p style="font-size: 16px; color: #333;">
                We received a request to reset your ShareDrive account password.
            </p>
            <p style="font-size: 16px; color: #333;">
                Click the button below to reset your password. This link will expire in 30 minutes for security reasons.
            </p>
            <div style="text-align: center; margin: 30px 0;">
                <a href="{reset_url}" style="background-color: #007bff; color: white; text-decoration: none; padding: 12px 24px; border-radius: 5px; font-size: 16px; display: inline-block;">
                    Reset Password
                </a>
            </div>
            <p style="font-size: 14px; color: #666;">
                If you did not request a password reset, you can safely ignore this email.
            </p>
            <hr style="margin: 30px 0;">
            <p style="font-size: 12px; color: #999;">
                &copy; {datetime.now().year} ShareDrive. All rights reserved.
            </p>
        </div>
    </body>
    </html>
    """

    send_email(
        to=user.email,
        subject="ShareDrive Password Reset Request",
        body=html_body,
        html=True 
    )

    return {"message": "Password reset link sent to your email."}, 200



def reset_password(token, new_password):
    try:
        decoded = decode_token(token)
    except Exception as e:
        return {"error": f"Invalid or expired token: {str(e)}"}, 400

    if decoded.get("purpose") != "password_reset":
        return {"error": "Invalid token purpose."}, 400

    user_id = decoded.get("sub")  
    user = User.query.get(user_id)

    if not user or user.is_deleted:
        return {"error": "User not found."}, 404

    hashed_password = bcrypt.generate_password_hash(new_password).decode('utf-8')

    user.password = hashed_password
    user.updated_at = datetime.now(timezone.utc)
    db.session.commit()

    return {"message": "Password has been reset successfully."}, 200