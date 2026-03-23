"""
Authentication Service Module
Handles user registration, login, verification, and notifications
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

import random
import string
import secrets
from datetime import datetime, timedelta
from functools import wraps
from flask import request, jsonify
import jwt
import sys

# Test/Development mode - logs codes to stdout instead of sending real email/SMS
TEST_MODE = os.environ.get("TEST_MODE", "true").lower() == "true"

try:
    import africastakling
    AFRICATALKING_AVAILABLE = True
except:
    AFRICATALKING_AVAILABLE = False

try:
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    EMAIL_AVAILABLE = True
except:
    EMAIL_AVAILABLE = False

from database import db
from models import User


class AuthService:
    """Handles authentication operations"""
    
    SECRET_KEY = os.environ.get("SECRET_KEY", "duka-smart-secret-2024")
    TOKEN_EXPIRY = 30 * 24 * 60 * 60  # 30 days in seconds
    
    @staticmethod
    def generate_verification_code():
        """Generate a 6-digit verification code"""
        return ''.join(random.choices(string.digits, k=6))
    
    @staticmethod
    def generate_verification_token():
        """Generate a secure verification token"""
        return secrets.token_urlsafe(32)
    
    @staticmethod
    def register_user(name, email, phone, password, business_name=None, business_type=None):
        """
        Register a new user
        Returns: (success: bool, message: str, user: dict or None)
        """
        # Validate inputs
        if not name or not phone or not password:
            return False, "Name, phone, and password are required", None
        
        # Check if user exists
        existing = User.query.filter(
            (User.phone == phone) | (User.email == email if email else False)
        ).first()
        
        if existing:
            return False, "User with this phone or email already exists", None
        
        # Create user
        user = User(
            name=name,
            email=email,
            phone=phone,
            business_name=business_name,
            business_type=business_type,
            verification_token=AuthService.generate_verification_token(),
            is_verified=False
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        return True, "Registration successful. Verify your account.", user.to_dict()
    
    @staticmethod
    def login_user(identifier, password):
        """
        Login user with phone/email and password
        identifier: phone number or email
        password: user password
        Returns: (success: bool, message: str, token: str or None, user: dict or None)
        """
        # Find user by phone or email
        user = User.query.filter(
            (User.phone == identifier) | (User.email == identifier)
        ).first()
        
        if not user:
            return False, "Invalid phone/email or password", None, None
        
        if not user.check_password(password):
            return False, "Invalid phone/email or password", None, None
        
        # Generate JWT token
        token_data = {
            "user_id": user.id,
            "phone": user.phone,
            "exp": datetime.utcnow() + timedelta(seconds=AuthService.TOKEN_EXPIRY)
        }
        token = jwt.encode(token_data, AuthService.SECRET_KEY, algorithm="HS256")
        
        # Update last login
        user.last_login = datetime.utcnow()
        db.session.commit()
        
        return True, "Login successful", token, user.to_dict()
    
    @staticmethod
    def verify_user(user_id, verification_code):
        """
        Verify user with verification code
        Returns: (success: bool, message: str)
        """
        user = User.query.get(user_id)
        if not user:
            return False, "User not found"
        
        # In real implementation, check against stored verification code
        # For now, accept any 6-digit code
        if len(verification_code) == 6 and verification_code.isdigit():
            user.is_verified = True
            db.session.commit()
            return True, "Email verified successfully"
        
        return False, "Invalid verification code"
    
    @staticmethod
    def enable_biometric(user_id, biometric_data):
        """
        Enable biometric authentication for user
        biometric_data: fingerprint hash or face recognition data
        Returns: (success: bool, message: str)
        """
        user = User.query.get(user_id)
        if not user:
            return False, "User not found"
        
        user.biometric_enabled = True
        user.biometric_data = biometric_data[:255]  # Store first 255 chars
        db.session.commit()
        
        return True, "Biometric authentication enabled"
    
    @staticmethod
    def verify_biometric(user_id, biometric_data):
        """
        Verify biometric data for user
        Returns: (success: bool, message: str, token: str or None)
        """
        user = User.query.get(user_id)
        if not user:
            return False, "User not found", None
        
        if not user.biometric_enabled:
            return False, "Biometric not enabled for this user", None
        
        # Simple biometric verification (in production, use proper matching)
        if user.biometric_data == biometric_data:
            token_data = {
                "user_id": user.id,
                "phone": user.phone,
                "exp": datetime.utcnow() + timedelta(seconds=AuthService.TOKEN_EXPIRY)
            }
            token = jwt.encode(token_data, AuthService.SECRET_KEY, algorithm="HS256")
            user.last_login = datetime.utcnow()
            db.session.commit()
            return True, "Biometric verified", token
        
        return False, "Biometric verification failed", None
    
    @staticmethod
    def refresh_token(token):
        """
        Refresh an existing token
        Returns: (success: bool, message: str, new_token: str or None)
        """
        try:
            payload = jwt.decode(token, AuthService.SECRET_KEY, algorithms=["HS256"])
            user_id = payload.get("user_id")
            user = User.query.get(user_id)
            
            if not user:
                return False, "User not found", None
            
            new_token_data = {
                "user_id": user.id,
                "phone": user.phone,
                "exp": datetime.utcnow() + timedelta(seconds=AuthService.TOKEN_EXPIRY)
            }
            new_token = jwt.encode(new_token_data, AuthService.SECRET_KEY, algorithm="HS256")
            return True, "Token refreshed", new_token
        except jwt.ExpiredSignatureError:
            return False, "Token expired", None
        except jwt.InvalidTokenError:
            return False, "Invalid token", None


class NotificationService:
    """Handles email and SMS notifications"""
    
    # Email configuration
    EMAIL_SENDER = os.environ.get("EMAIL_SENDER", "noreply@dukasmart.com")
    EMAIL_PASSWORD = os.environ.get("EMAIL_PASSWORD", "")
    SMTP_SERVER = os.environ.get("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT = int(os.environ.get("SMTP_PORT", 587))
    
    # AfricasTalking configuration
    AFRICATALKING_API_KEY = os.environ.get("AFRICATALKING_API_KEY", "")
    AFRICATALKING_USERNAME = os.environ.get("AFRICATALKING_USERNAME", "")
    
    @staticmethod
    def send_email(recipient_email, subject, html_body, plain_text=None):
        """
        Send email to recipient
        Returns: (success: bool, message: str)
        """
        if not EMAIL_AVAILABLE:
            return False, "Email service not available"
        
        if not NotificationService.EMAIL_PASSWORD:
            return False, "Email credentials not configured"
        
        try:
            msg = MIMEMultipart("alternative")
            msg["Subject"] = subject
            msg["From"] = NotificationService.EMAIL_SENDER
            msg["To"] = recipient_email
            
            if plain_text:
                msg.attach(MIMEText(plain_text, "plain"))
            msg.attach(MIMEText(html_body, "html"))
            
            server = smtplib.SMTP(NotificationService.SMTP_SERVER, NotificationService.SMTP_PORT)
            server.starttls()
            server.login(NotificationService.EMAIL_SENDER, NotificationService.EMAIL_PASSWORD)
            server.sendmail(NotificationService.EMAIL_SENDER, [recipient_email], msg.as_string())
            server.quit()
            
            return True, "Email sent successfully"
        except Exception as e:
            return False, f"Failed to send email: {str(e)}"
    
    @staticmethod
    def send_sms(phone_number, message):
        """
        Send SMS using AfricasTalking API
        Returns: (success: bool, message: str)
        """
        if not AFRICATALKING_AVAILABLE:
            return False, "SMS service not available"
        
        if not NotificationService.AFRICATALKING_API_KEY:
            return False, "AfricasTalking credentials not configured"
        
        try:
            import africastalking
            
            africastalking.initialize(
                username=NotificationService.AFRICATALKING_USERNAME,
                api_key=NotificationService.AFRICATALKING_API_KEY
            )
            sms = africastalking.SMS
            
            response = sms.send(message, [phone_number])
            
            if response["SMSMessageData"]["Recipients"]:
                return True, "SMS sent successfully"
            else:
                return False, "Failed to send SMS"
        except Exception as e:
            return False, f"Failed to send SMS: {str(e)}"
    
    @staticmethod
    def send_registration_email(user_email, user_name, verification_code):
        """Send registration confirmation email with verification code"""
        # Test mode: log to console instead of sending real email
        if TEST_MODE:
            msg = f"📧 TEST MODE - Verification Email: To={user_email}, Code={verification_code}"
            print(msg, file=sys.stdout)
            return True, msg
        
        subject = "Welcome to Duka Smart - Verify Your Email"
        html_body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px;">
                <div style="background-color: white; padding: 20px; border-radius: 10px; max-width: 500px; margin: auto;">
                    <h2 style="color: #333;">Welcome to Duka Smart! 🎉</h2>
                    <p>Hi {user_name},</p>
                    <p>Thank you for registering with Duka Smart. To verify your email and activate your account, please use the following code:</p>
                    
                    <div style="background-color: #f0f0f0; padding: 15px; border-radius: 5px; text-align: center; margin: 20px 0;">
                        <h3 style="color: #e74c3c; margin: 0; letter-spacing: 2px;">{verification_code}</h3>
                    </div>
                    
                    <p>This code will expire in 24 hours.</p>
                    <p>If you didn't register for this account, please ignore this email.</p>
                    
                    <hr style="margin-top: 20px; border: none; border-top: 1px solid #ddd;">
                    <p style="color: #666; font-size: 12px;">
                        Duka Smart - Your Business Management Solution<br>
                        Support: support@dukasmart.com
                    </p>
                </div>
            </body>
        </html>
        """
        
        plain_text = f"Your verification code is: {verification_code}\n\nThis code will expire in 24 hours."
        
        return NotificationService.send_email(user_email, subject, html_body, plain_text)
    
    @staticmethod
    def send_registration_sms(phone_number, verification_code, user_name="User"):
        """Send registration verification SMS"""
        # Test mode: log to console instead of sending real SMS
        if TEST_MODE:
            msg = f"📱 TEST MODE - Verification SMS: To={phone_number}, Code={verification_code}"
            print(msg, file=sys.stdout)
            return True, msg
        
        message = f"Welcome to Duka Smart! Your verification code is: {verification_code}. This code expires in 24 hours."
        return NotificationService.send_sms(phone_number, message)
    
    @staticmethod
    def send_login_alert(user_email, user_name, login_time, device="Web"):
        """Send login alert email"""
        # Test mode: log to console instead of sending real email
        if TEST_MODE:
            msg = f"🔐 TEST MODE - Login Alert: To={user_email}, User={user_name}, Time={login_time}, Device={device}"
            print(msg, file=sys.stdout)
            return True, msg
        
        subject = "Duka Smart - New Login Detected"
        html_body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px;">
                <div style="background-color: white; padding: 20px; border-radius: 10px; max-width: 500px; margin: auto;">
                    <h2 style="color: #333;">Login Alert 🔐</h2>
                    <p>Hi {user_name},</p>
                    <p>A new login to your Duka Smart account has been detected.</p>
                    
                    <div style="background-color: #f0f0f0; padding: 15px; border-radius: 5px; margin: 20px 0;">
                        <p><strong>Login Details:</strong></p>
                        <p>🕐 Time: {login_time}</p>
                        <p>📱 Device: {device}</p>
                    </div>
                    
                    <p>If this wasn't you, please change your password immediately.</p>
                    
                    <hr style="margin-top: 20px; border: none; border-top: 1px solid #ddd;">
                    <p style="color: #666; font-size: 12px;">
                        Duka Smart - Your Business Management Solution
                    </p>
                </div>
            </body>
        </html>
        """
        
        return NotificationService.send_email(user_email, subject, html_body)
    
    @staticmethod
    def send_password_reset_email(user_email, user_name, reset_token):
        """Send password reset email"""
        reset_link = f"https://yourdomain.com/reset-password?token={reset_token}"
        subject = "Reset Your Duka Smart Password"
        html_body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px;">
                <div style="background-color: white; padding: 20px; border-radius: 10px; max-width: 500px; margin: auto;">
                    <h2 style="color: #333;">Password Reset Request</h2>
                    <p>Hi {user_name},</p>
                    <p>We received a request to reset your password. Click the link below to proceed:</p>
                    
                    <div style="text-align: center; margin: 20px 0;">
                        <a href="{reset_link}" style="background-color: #3498db; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">
                            Reset Password
                        </a>
                    </div>
                    
                    <p>This link will expire in 24 hours.</p>
                    <p>If you didn't request this, please ignore this email.</p>
                    
                    <hr style="margin-top: 20px; border: none; border-top: 1px solid #ddd;">
                    <p style="color: #666; font-size: 12px;">
                        Duka Smart - Your Business Management Solution
                    </p>
                </div>
            </body>
        </html>
        """
        
        return NotificationService.send_email(user_email, subject, html_body)


def token_required(f):
    """Decorator to protect routes that require authentication"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Check for token in headers
        if "Authorization" in request.headers:
            auth_header = request.headers.get("Authorization")
            try:
                token = auth_header.split(" ")[1]
            except IndexError:
                return jsonify({"error": "Invalid token format"}), 401
        
        if not token:
            return jsonify({"error": "Token is missing"}), 401
        
        try:
            payload = jwt.decode(token, AuthService.SECRET_KEY, algorithms=["HS256"])
            current_user_id = payload.get("user_id")
            current_user = User.query.get(current_user_id)
            
            if not current_user:
                return jsonify({"error": "User not found"}), 401
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token has expired"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token"}), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated
