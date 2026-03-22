"""
Authentication Routes
Handles registration, login, verification, and security
"""
from flask import Blueprint, request, jsonify
from auth_service import AuthService, NotificationService, token_required
from models import User
from database import db

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    """
    Register a new user
    Expected JSON:
    {
        "name": "John Doe",
        "email": "john@example.com",
        "phone": "0712345678",
        "password": "secure_password",
        "business_name": "My Shop",
        "business_type": "retail"
    }
    """
    data = request.json or {}
    
    name = data.get("name", "").strip()
    email = data.get("email", "").strip() or None
    phone = data.get("phone", "").strip()
    password = data.get("password", "").strip()
    business_name = data.get("business_name", "").strip()
    business_type = data.get("business_type", "").strip()
    
    # Validate inputs
    if not name or not phone or not password:
        return jsonify({"success": False, "message": "Name, phone, and password are required"}), 400
    
    if len(password) < 6:
        return jsonify({"success": False, "message": "Password must be at least 6 characters"}), 400
    
    # Register user
    success, message, user = AuthService.register_user(
        name=name,
        email=email,
        phone=phone,
        password=password,
        business_name=business_name,
        business_type=business_type
    )
    
    if not success:
        return jsonify({"success": False, "message": message}), 409
    
    # Generate verification code
    verification_code = AuthService.generate_verification_code()
    user_obj = User.query.get(user["id"])
    user_obj.verification_code = verification_code  # Store for verification
    db.session.commit()
    
    # Send verification via email and/or SMS
    if email:
        email_success, email_msg = NotificationService.send_registration_email(
            email, name, verification_code
        )
    
    sms_success, sms_msg = NotificationService.send_registration_sms(
        phone, verification_code, name
    )
    
    return jsonify({
        "success": True,
        "message": "Registration successful! Check your email/SMS for verification code.",
        "user": user,
        "verification_methods": {
            "email": email is not None,
            "sms": True
        }
    }), 201


@auth_bp.route("/verify", methods=["POST"])
def verify_email():
    """
    Verify user with verification code
    Expected JSON:
    {
        "user_id": 1,
        "verification_code": "123456"
    }
    """
    data = request.json or {}
    user_id = data.get("user_id")
    verification_code = data.get("verification_code", "").strip()
    
    if not user_id or not verification_code:
        return jsonify({"success": False, "message": "User ID and verification code required"}), 400
    
    success, message = AuthService.verify_user(user_id, verification_code)
    
    if success:
        user = User.query.get(user_id)
        return jsonify({
            "success": True,
            "message": message,
            "user": user.to_dict()
        }), 200
    else:
        return jsonify({"success": False, "message": message}), 400


@auth_bp.route("/login", methods=["POST"])
def login():
    """
    Login user with phone/email and password
    Expected JSON:
    {
        "identifier": "0712345678" or "john@example.com",
        "password": "password"
    }
    """
    data = request.json or {}
    identifier = data.get("identifier", "").strip()
    password = data.get("password", "").strip()
    
    if not identifier or not password:
        return jsonify({"success": False, "message": "Phone/email and password required"}), 400
    
    success, message, token, user = AuthService.login_user(identifier, password)
    
    if not success:
        return jsonify({"success": False, "message": message}), 401
    
    # Send login alert if email exists
    if user and user.get("email"):
        NotificationService.send_login_alert(
            user["email"], user["name"], 
            datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"), 
            "Web Application"
        )
    
    return jsonify({
        "success": True,
        "message": message,
        "token": token,
        "user": user
    }), 200


@auth_bp.route("/refresh-token", methods=["POST"])
def refresh_token():
    """
    Refresh authentication token
    Expected JSON:
    {
        "token": "existing_jwt_token"
    }
    """
    data = request.json or {}
    token = data.get("token", "").strip()
    
    if not token:
        return jsonify({"success": False, "message": "Token required"}), 400
    
    success, message, new_token = AuthService.refresh_token(token)
    
    if not success:
        return jsonify({"success": False, "message": message}), 401
    
    return jsonify({
        "success": True,
        "message": message,
        "token": new_token
    }), 200


@auth_bp.route("/biometric/enable", methods=["POST"])
@token_required
def enable_biometric(current_user):
    """
    Enable biometric authentication
    Expected JSON:
    {
        "biometric_data": "fingerprint_hash_or_face_data"
    }
    """
    data = request.json or {}
    biometric_data = data.get("biometric_data", "").strip()
    
    if not biometric_data:
        return jsonify({"success": False, "message": "Biometric data required"}), 400
    
    success, message = AuthService.enable_biometric(current_user.id, biometric_data)
    
    if success:
        return jsonify({
            "success": True,
            "message": message,
            "user": current_user.to_dict()
        }), 200
    else:
        return jsonify({"success": False, "message": message}), 400


@auth_bp.route("/biometric/login", methods=["POST"])
def biometric_login():
    """
    Login using biometric data
    Expected JSON:
    {
        "user_id": 1,
        "biometric_data": "fingerprint_hash"
    }
    """
    data = request.json or {}
    user_id = data.get("user_id")
    biometric_data = data.get("biometric_data", "").strip()
    
    if not user_id or not biometric_data:
        return jsonify({"success": False, "message": "User ID and biometric data required"}), 400
    
    success, message, token = AuthService.verify_biometric(user_id, biometric_data)
    
    if success:
        user = User.query.get(user_id)
        return jsonify({
            "success": True,
            "message": message,
            "token": token,
            "user": user.to_dict()
        }), 200
    else:
        return jsonify({"success": False, "message": message}), 401


@auth_bp.route("/change-password", methods=["POST"])
@token_required
def change_password(current_user):
    """
    Change user password
    Expected JSON:
    {
        "old_password": "current_password",
        "new_password": "new_secure_password"
    }
    """
    data = request.json or {}
    old_password = data.get("old_password", "").strip()
    new_password = data.get("new_password", "").strip()
    
    if not old_password or not new_password:
        return jsonify({"success": False, "message": "Both passwords required"}), 400
    
    if not current_user.check_password(old_password):
        return jsonify({"success": False, "message": "Current password is incorrect"}), 401
    
    if len(new_password) < 6:
        return jsonify({"success": False, "message": "New password must be at least 6 characters"}), 400
    
    current_user.set_password(new_password)
    db.session.commit()
    
    return jsonify({
        "success": True,
        "message": "Password changed successfully"
    }), 200


@auth_bp.route("/profile", methods=["GET"])
@token_required
def get_profile(current_user):
    """Get current user profile"""
    return jsonify({
        "success": True,
        "user": current_user.to_dict()
    }), 200


@auth_bp.route("/profile", methods=["PUT"])
@token_required
def update_profile(current_user):
    """
    Update user profile
    Expected JSON:
    {
        "name": "New Name",
        "business_name": "New Business",
        "business_type": "retail"
    }
    """
    data = request.json or {}
    
    if "name" in data:
        current_user.name = data["name"].strip()
    
    if "business_name" in data:
        current_user.business_name = data["business_name"].strip()
    
    if "business_type" in data:
        current_user.business_type = data["business_type"].strip()
    
    db.session.commit()
    
    return jsonify({
        "success": True,
        "message": "Profile updated successfully",
        "user": current_user.to_dict()
    }), 200


@auth_bp.route("/logout", methods=["POST"])
@token_required
def logout(current_user):
    """Logout user (token invalidation happens on client side)"""
    return jsonify({
        "success": True,
        "message": "Logged out successfully"
    }), 200


# Import datetime for login alert
from datetime import datetime
