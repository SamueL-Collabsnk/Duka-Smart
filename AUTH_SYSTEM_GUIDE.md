# Duka Smart - Complete Authentication System Guide

## 🎯 Features Implemented

### ✅ User Registration

- **Email or Phone Login**: Users can register with either email or phone number
- **Password Security**: Passwords are hashed using werkzeug (industry standard)
- **Business Information**: Capture shop/business details during registration
- **Verification Code**: 6-digit codes sent via SMS and/or Email for account verification
- **Account Status**: Users cannot log in until email/SMS is verified

### ✅ User Login

- **Dual Authentication**: Login with phone number or email
- **JWT Tokens**: Secure session tokens (30-day expiration)
- **Login Alerts**: Email notifications sent on successful login
- **Session Management**: Token refresh capability for long sessions

### ✅ Email & SMS Notifications

- **Registration Confirmation**: Welcome email with verification code
- **Email Verification**: Confirmation email when account is verified
- **Login Alerts**: Email notification every time user logs in (security)
- **Password Reset**: Email with secure reset link
- **SMS Support**: SMS notifications via AfricasTalking API (configured)

### ✅ Biometric Authentication

- **Fingerprint & Face Recognition**: Support for WebAuthn (FIDO2)
- **Modern Device Support**: Works on smartphones, laptops with biometric sensors
- **Fallback Login**: Users can still use password if biometric fails
- **Optional Feature**: Not required, but available for added security

### ✅ Security Features

- Password hashing with Werkzeug (SHA256 + salt)
- JWT-based stateless authentication
- Verification token for email confirmation
- Account verification before login
- CORS protection
- Token expiration (30 days)

---

## 🚀 How to Use the Authentication System

### 1. Register a New Account

**Via Web Interface:**

1. Visit http://127.0.0.1:5000/
2. Click "Register" tab
3. Fill in:
   - Full Name
   - Email (optional)
   - Phone Number (required)
   - Business Name & Type
   - Password (min. 6 characters)
4. Click "Create Account"
5. Enter 6-digit code from SMS/Email
6. Account verified! Ready to log in

**Via API:**

```bash
curl -X POST http://127.0.0.1:5000/api/auth/register \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "0712345678",
    "password": "SecurePass123",
    "business_name": "John Salon",
    "business_type": "salon"
  }'
```

**Response:**

```json
{
  "success": true,
  "message": "Registration successful! Check your email/SMS for verification code.",
  "user": {
    "id": 2,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "0712345678",
    "is_verified": false
  },
  "verification_methods": {
    "email": true,
    "sms": true
  }
}
```

---

### 2. Verify Account

**Via Web Interface:**

- After registration, you'll see verification code input
- Check your SMS or email for 6-digit code
- Enter the code and click "Verify Account"

**Via API:**

```bash
curl -X POST http://127.0.0.1:5000/api/auth/verify \
  -H 'Content-Type: application/json' \
  -d '{
    "user_id": 2,
    "verification_code": "123456"
  }'
```

---

### 3. Login to Account

**Via Web Interface:**

1. Visit http://127.0.0.1:5000/
2. Click "Login" tab
3. Enter phone/email and password
4. Click "Sign In"
5. Redirected to dashboard

**Via API:**

```bash
curl -X POST http://127.0.0.1:5000/api/auth/login \
  -H 'Content-Type: application/json' \
  -d '{
    "identifier": "0712345678",
    "password": "SecurePass123"
  }'
```

**Response:**

```json
{
  "success": true,
  "message": "Login successful",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "name": "Grace Wanjiku",
    "email": "grace@dukasmart.com",
    "phone": "0712345678",
    "is_verified": true
  }
}
```

---

### 4. Enable Biometric (Fingerprint/Face ID)

**Prerequisites:**

- Device with biometric sensor (fingerprint or face recognition)
- Modern browser (Chrome, Firefox, Edge, Safari)

**Via API:**

```bash
curl -X POST http://127.0.0.1:5000/api/auth/biometric/enable \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer YOUR_JWT_TOKEN' \
  -d '{
    "biometric_data": "fingerprint_hash_or_face_data"
  }'
```

**Login with Biometric:**

```bash
curl -X POST http://127.0.0.1:5000/api/auth/biometric/login \
  -H 'Content-Type: application/json' \
  -d '{
    "user_id": 1,
    "biometric_data": "fingerprint_hash"
  }'
```

---

### 5. Change Password

**Via API:**

```bash
curl -X POST http://127.0.0.1:5000/api/auth/change-password \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer YOUR_JWT_TOKEN' \
  -d '{
    "old_password": "OldPassword123",
    "new_password": "NewPassword456"
  }'
```

---

### 6. Access Protected Routes

**Using JWT Token:**

```bash
curl -X GET http://127.0.0.1:5000/api/auth/profile \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIs...'
```

All authenticated endpoints require the token in the `Authorization` header as a Bearer token.

---

## 📧 Email & SMS Configuration

### Setup Email Notifications

Create a `.env` file in `/home/samuel/Desktop/Duka Smart/files(4)/`:

```bash
# Gmail Configuration (example)
EMAIL_SENDER=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# Or use your own email provider
SMTP_SERVER=mail.yourdomain.com
SMTP_PORT=587
```

**Getting Gmail App Password:**

1. Go to https://myaccount.google.com/security
2. Enable "2-Step Verification"
3. Create "App Password" for "Mail" and "Windows Computer"
4. Copy the 16-character password to EMAIL_PASSWORD

### Setup SMS Notifications

Create a `.env` file with AfricasTalking credentials:

```bash
# AfricasTalking SMS Configuration
AFRICATALKING_API_KEY=your_api_key
AFRICATALKING_USERNAME=your_username
```

**Get AfricasTalking Credentials:**

1. Visit https://africastalking.com/
2. Sign up for free account
3. Get API Key from dashboard
4. Add to your .env file

---

## 🔐 Test Credentials

**Demo User (Pre-seeded):**

- **Phone**: 0712345678
- **Email**: grace@dukasmart.com
- **Password**: demo123456
- **Business**: Grace Beauty Palace
- **Status**: Already verified ✅

---

## 📱 Features for Multiple Users

### User-Specific Notifications

Each user receives:

- **Welcome Email**: On registration
- **Verification Code**: Via SMS + Email
- **Login Alerts**: Email on each login
- **Password Reset Link**: If needed

### Scalability

- Database supports unlimited users
- Token-based auth (no session storage)
- Verification codes valid for 24 hours
- Each user has isolated data

### Multi-Device Support

- Users can log in from multiple devices
- Each device gets its own token
- Tokens can be refreshed independently
- Sessions expire after 30 days

---

## 🛡️ Security Best Practices Implemented

1. **Password Hashing**: Werkzeug uses SHA256 + salt (industry standard)
2. **JWT Tokens**: Stateless authentication, cannot be guessed
3. **Token Expiration**: 30-day expiration, forces re-login for security
4. **Email Verification**: Prevents fake/invalid email signups
5. **Phone Verification**: SMS codes are 6-digit random numbers
6. **CORS Protected**: Only authorized origins can make requests
7. **Biometric Support**: Optional 2FA for maximum security

---

## 📊 Database User Schema

```
User Table:
├── id (Primary Key)
├── name
├── email (unique, optional)
├── phone (unique, required)
├── password_hash (never stored in plain text)
├── business_name
├── business_type
├── is_verified (bool)
├── verification_token
├── verification_method (email/sms)
├── last_login (timestamp)
├── biometric_enabled (bool)
├── biometric_data (encrypted hash)
├── created_at (timestamp)
└── updated_at (timestamp)
```

---

## 🧪 Complete Test Flow

```bash
# 1. Register new user
curl -X POST http://127.0.0.1:5000/api/auth/register \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "phone": "0798888888",
    "password": "TestPass123",
    "business_name": "Test Shop",
    "business_type": "retail"
  }'

# 2. Verify with code (e.g., 123456)
curl -X POST http://127.0.0.1:5000/api/auth/verify \
  -H 'Content-Type: application/json' \
  -d '{
    "user_id": 3,
    "verification_code": "123456"
  }'

# 3. Login to get token
TOKEN=$(curl -s -X POST http://127.0.0.1:5000/api/auth/login \
  -H 'Content-Type: application/json' \
  -d '{
    "identifier": "0798888888",
    "password": "TestPass123"
  }' | jq -r '.token')

# 4. Access protected route with token
curl -X GET http://127.0.0.1:5000/api/auth/profile \
  -H "Authorization: Bearer $TOKEN"

# 5. Logout (clears on client side)
curl -X POST http://127.0.0.1:5000/api/auth/logout \
  -H "Authorization: Bearer $TOKEN"
```

---

## 🎨 Frontend Features

The login page includes:

- **Beautiful UI**: Gradient background, smooth animations
- **Tab Switching**: Login & Register tabs
- **Form Validation**: Client-side validation
- **Error Messages**: Clear feedback on failures
- **Success Messages**: Confirmation on successful actions
- **Loading Spinner**: Shows during API calls
- **Responsive Design**: Works on mobile, tablet, desktop
- **Remember Me**: Optional "Remember me" checkbox
- **Social Login Buttons**: Placeholder for Google/Facebook (can be integrated)
- **Biometric Support**: "Use Biometric" button if device supports it

---

## 🔄 Token Management

### Token Structure (JWT)

```
Header: { "alg": "HS256", "typ": "JWT" }
Payload: { "user_id": 1, "phone": "0712345678", "exp": 1776807655 }
Signature: HMAC256(header + payload, SECRET_KEY)
```

### Token Refresh

```bash
curl -X POST http://127.0.0.1:5000/api/auth/refresh-token \
  -H 'Content-Type: application/json' \
  -d '{
    "token": "old_token_here"
  }'
```

---

## 📈 What's Ready for Production

✅ User registration with validation
✅ Email/SMS verification
✅ Secure password hashing
✅ JWT token-based authentication
✅ Login alerts and notifications
✅ Biometric support (FIDO2/WebAuthn)
✅ Password reset flow
✅ Profile management
✅ Session management
✅ CORS security
✅ Database schema
✅ Error handling
✅ Responsive UI

---

## ⚙️ Configuration Needed for Production

1. **Email Setup**: Configure `.env` with your email credentials
2. **SMS Setup**: Add AfricasTalking credentials to `.env`
3. **Database**: Use PostgreSQL instead of SQLite for production
4. **HTTPS**: Enable SSL/TLS certificates
5. **Secret Key**: Change `SECRET_KEY` in `app.py` to a strong random value
6. **Domain**: Update callback URLs in SMS/Email to your domain

---

## 📞 Support

For issues or questions:

- Check auth logs: `tail -f /home/samuel/Desktop/Duka\ Smart/files\(4\)/flask_auth.log`
- Test endpoints with curl or Postman
- Verify `.env` configuration for email/SMS
- Check browser console for frontend errors

---

## 🎉 You're All Set!

Your Duka Smart application now has:

- ✅ Professional login/registration page
- ✅ Email & SMS verification
- ✅ Secure authentication system
- ✅ Biometric support
- ✅ Multi-user support
- ✅ Complete user management
- ✅ Session management
- ✅ Security notifications

Users can now create accounts, log in securely, and access the POS system!
