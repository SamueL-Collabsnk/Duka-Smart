# 📧 Email & SMS Verification Setup Guide

## Overview

Your Duka Smart application now has built-in email and SMS verification:

- ✅ **Email Verification**: Sends 6-digit code via Gmail SMTP
- ✅ **SMS Verification**: Sends 6-digit code via AfricasTalking API
- ✅ **Registration**: Sends verification code automatically on signup
- ✅ **Verification**: User must enter code to activate account

---

## Quick Setup (5 minutes)

### Option 1: Gmail Email Verification ⭐ EASIEST

#### Step 1: Get Gmail App Password

1. Go to: https://myaccount.google.com/
2. Click **Security** (left sidebar)
3. Under "How you sign in to Google", enable **2-Step Verification** (if not already)
4. Go to: https://myaccount.google.com/apppasswords
5. Select **Mail** and **Windows Computer** (or your device)
6. Click **Generate**
7. **Copy the 16-character password** (without spaces)
   - Example: `abcdefghijklmnop`

#### Step 2: Update .env File

Edit `/home/samuel/Desktop/Duka Smart/.env`:

```env
# Email Configuration - Using Gmail
EMAIL_SENDER=your-gmail-address@gmail.com
EMAIL_PASSWORD=abcdefghijklmnop
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

**Replace:**

- `your-gmail-address@gmail.com` → Your actual Gmail address
- `abcdefghijklmnop` → Your 16-character app password from step 1

#### Step 3: Restart App

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
pkill -f app.py
../.venv/bin/python app.py
```

✅ **Done!** Email verification now works!

---

### Option 2: SMS Verification via AfricasTalking

#### Step 1: Create AfricasTalking Account

1. Go to: https://africastalking.com/
2. Click **Sign Up**
3. Fill in your details:
   - Name
   - Email
   - Phone number (must be Kenyan: +254XXXXXXXXX)
   - Business name
4. Verify your email
5. Log in to your dashboard

#### Step 2: Get API Credentials

1. Go to Dashboard: https://africastalking.com/app/settings/
2. Find **API Key** and **Username** sections
3. Under **Username**, you'll see your sandbox username (e.g., `sandbox`)
4. Under **API Key**, click **View** to see your API Key
5. Copy both:
   - **API Key** (long string)
   - **Username** (usually `sandbox` for testing)

#### Step 3: Update .env File

Edit `/home/samuel/Desktop/Duka Smart/.env`:

```env
# SMS Configuration - Using AfricasTalking
AFRICATALKING_API_KEY=your-api-key-here
AFRICATALKING_USERNAME=sandbox
```

**Replace:**

- `your-api-key-here` → Your actual API key from AfricasTalking
- `sandbox` → Your username (usually `sandbox` for testing, or your business username for production)

#### Step 4: Test SMS (Sandbox Mode)

In sandbox mode, SMS is **NOT actually sent** but the system will report success.

To send **real SMS**:

1. Contact AfricasTalking support to move from sandbox → production
2. Change `AFRICATALKING_USERNAME` from `sandbox` to your business username
3. Add credit to your account

#### Step 5: Restart App

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
pkill -f app.py
../.venv/bin/python app.py
```

✅ **Done!** SMS verification now works!

---

## How It Works (User Flow)

### Registration Process

```
User opens app
    ↓
Clicks "Register"
    ↓
Enters: Email, Phone, Password, Business Name
    ↓
Clicks "Sign Up"
    ↓
Backend receives registration
    ↓
Generates 6-digit code: 456789
    ↓
Sends email: "Your verification code is 456789"
    ↓
Sends SMS: "Duka Smart code: 456789"
    ↓
User sees: "Check your email/SMS for verification code"
```

### Verification Process

```
User receives email/SMS with code: 456789
    ↓
User enters code in app
    ↓
Backend checks if code matches
    ↓
If correct → Account activated ✅
If wrong → "Invalid code, try again" ❌
```

---

## API Endpoints

### 1. Register User

**POST** `/api/auth/register`

**Request:**

```json
{
  "name": "John Kipchoge",
  "email": "john@example.com",
  "phone": "0712345678",
  "password": "SecurePass123!",
  "business_name": "John's Hair Salon",
  "business_type": "salon"
}
```

**Response:**

```json
{
  "success": true,
  "message": "Registration successful! Check your email/SMS for verification code.",
  "user": {
    "id": 1,
    "name": "John Kipchoge",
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

**What happens:**

- User account created (not yet verified)
- 6-digit code generated
- Email sent to user
- SMS sent to user
- Frontend shows "Enter verification code" screen

---

### 2. Verify User Account

**POST** `/api/auth/verify`

**Request:**

```json
{
  "user_id": 1,
  "verification_code": "456789"
}
```

**Response (Success):**

```json
{
  "success": true,
  "message": "Account verified successfully! You can now login.",
  "user": {
    "id": 1,
    "name": "John Kipchoge",
    "is_verified": true
  }
}
```

**Response (Failure):**

```json
{
  "success": false,
  "message": "Invalid verification code"
}
```

---

### 3. Login User

**POST** `/api/auth/login`

**Request:**

```json
{
  "identifier": "0712345678",
  "password": "SecurePass123!"
}
```

**Response (Verified Account):**

```json
{
  "success": true,
  "message": "Login successful",
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "name": "John Kipchoge",
    "is_verified": true
  }
}
```

**Response (Not Verified):**

```json
{
  "success": false,
  "message": "Please verify your account first. Check your email for verification code."
}
```

---

## Testing Verification (Without Real Email/SMS)

If you want to test without Gmail/AfricasTalking:

### Test Mode

Comment out email/SMS sending in `files(4)/auth_service.py`:

```python
# In NotificationService class
@staticmethod
def send_registration_email(email, name, code):
    # return True, "Email sent" (for testing)
    print(f"TEST: Email to {email} - Code: {code}")
    return True, "Email sent (test mode)"

@staticmethod
def send_registration_sms(phone, code, name):
    # return True, "SMS sent" (for testing)
    print(f"TEST: SMS to {phone} - Code: {code}")
    return True, "SMS sent (test mode)"
```

Then check the **terminal/server logs** for the verification code instead of checking email/SMS.

---

## Frontend: Registration Page

Your app has a complete registration page with:

1. **Registration Form:**
   - Name field
   - Email field (optional but recommended)
   - Phone field
   - Password field
   - Business name field
   - Business type dropdown

2. **Verification Screen:**
   - 6-digit code input
   - "Verify" button
   - Resend code option (coming soon)

---

## Frontend: Login Page

Your app has a complete login page with:

1. **Login Form:**
   - Phone or Email input
   - Password input
   - "Login" button
   - "Register" link for new users

2. **Features:**
   - Session persistence (saved in localStorage)
   - Biometric login support (if enabled)
   - "Forgot password" link (coming soon)

---

## Troubleshooting

### Issue: Email not received

**Solution 1: Check Gmail settings**

- Make sure you generated App Password (not your regular Gmail password)
- App Password should be 16 characters without spaces
- Enable 2-Step Verification if not already enabled

**Solution 2: Check .env file**

```bash
cat /home/samuel/Desktop/Duka Smart/.env | grep EMAIL
```

Should show:

```
EMAIL_SENDER=your-gmail@gmail.com
EMAIL_PASSWORD=abcdefghijklmnop
```

**Solution 3: Check app logs**

```bash
tail -30 /home/samuel/Desktop/Duka Smart/files(4)/flask.log
```

Look for errors like `SMTP connection failed` or `Authentication failed`

### Issue: SMS not received

**Solution 1: Check AfricasTalking credentials**

```bash
cat /home/samuel/Desktop/Duka Smart/.env | grep AFRICATALKING
```

Should show:

```
AFRICATALKING_API_KEY=your-actual-key
AFRICATALKING_USERNAME=sandbox
```

**Solution 2: Check sandbox vs production**

- In **sandbox mode**: SMS messages are simulated (not actually sent)
- To send real SMS: Contact AfricasTalking to move to production

**Solution 3: Check account balance**

- AfricasTalking requires credit to send SMS
- Login to https://africastalking.com/ and check your balance

### Issue: Verification code not being generated

**Solution 1: Check if registration was successful**

- Look at the registration response
- Should have `"success": true`

**Solution 2: Check database**

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python -c "
from models import User
from database import db
from app import app
with app.app_context():
    user = User.query.order_by(User.id.desc()).first()
    if user:
        print(f'User: {user.name}')
        print(f'Email: {user.email}')
        print(f'Phone: {user.phone}')
        print(f'Verification Code: {user.verification_code}')
        print(f'Is Verified: {user.is_verified}')
"
```

---

## Production Checklist

Before deploying to production:

- [ ] Have valid Gmail account with 2-Step Verification enabled
- [ ] Generated Gmail App Password and added to .env
- [ ] Have AfricasTalking account (optional, for SMS)
- [ ] Upgraded from sandbox to production with AfricasTalking
- [ ] Added credit/billing to AfricasTalking account
- [ ] Changed `SECRET_KEY` in .env to a strong random string
- [ ] Changed `FLASK_DEBUG=False` in production
- [ ] Set up HTTPS/SSL certificate
- [ ] Test registration → verification → login flow completely
- [ ] Monitor email delivery rates
- [ ] Have SMS backup in case email fails

---

## Summary

✅ **Email Verification**: Working with Gmail SMTP  
✅ **SMS Verification**: Ready with AfricasTalking  
✅ **Registration**: Automatically sends codes  
✅ **Login**: Requires verification first  
✅ **Security**: 6-digit codes + JWT tokens

Your users can now securely register and verify their accounts via email or SMS!

---

## Next Steps

1. **Get credentials** (Gmail App Password or AfricasTalking API Key)
2. **Update .env** with your credentials
3. **Restart the app**
4. **Test registration** with your own email/phone
5. **Verify account** with the 6-digit code
6. **Login** with verified account

Need help? Check the logs:

```bash
tail -50 /home/samuel/Desktop/Duka Smart/files(4)/flask.log
```
