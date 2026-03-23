# 🎨 Email & SMS Verification - Frontend UI Guide

## User Journey

### Phase 1: Registration Page

```
┌─────────────────────────────────────────┐
│         DUKA SMART REGISTRATION         │
├─────────────────────────────────────────┤
│                                         │
│  Full Name:   [                    ]    │
│                                         │
│  Email:       [                    ]    │
│                                         │
│  Phone:       [0712345678           ]    │
│                                         │
│  Password:    [••••••••••           ]    │
│                                         │
│  Business:    [John's Hair Salon    ]    │
│                                         │
│  Type:        [Salon ▼              ]    │
│                                         │
│  [ Create Account ]                     │
│                                         │
│  Already have account? Login            │
└─────────────────────────────────────────┘
```

### Phase 2: Verification Code Screen

**User sees after clicking "Create Account":**

```
┌─────────────────────────────────────────┐
│       VERIFY YOUR ACCOUNT               │
├─────────────────────────────────────────┤
│                                         │
│  ✓ Registration successful!             │
│                                         │
│  We've sent a 6-digit code to:         │
│                                         │
│  📧 john@example.com                   │
│  📱 0712345678                         │
│                                         │
│  Enter verification code:               │
│                                         │
│  [4] [5] [6] [7] [8] [9]               │
│                                         │
│  [ Verify Account ]                     │
│                                         │
│  Didn't receive code? Resend            │
│  Wrong phone/email? Change              │
│                                         │
└─────────────────────────────────────────┘
```

### Phase 3: Login Page

**After account is verified:**

```
┌─────────────────────────────────────────┐
│         DUKA SMART LOGIN                │
├─────────────────────────────────────────┤
│                                         │
│  Phone or Email:                       │
│  [0712345678 or john@example.com   ]    │
│                                         │
│  Password:                              │
│  [••••••••••••••••••••••••••••    ]    │
│                                         │
│  [ Login ]                              │
│                                         │
│  ☐ Remember me                          │
│  ☐ Use Biometric (if available)         │
│                                         │
│  New user? Register                     │
│  Forgot password? Reset                 │
│                                         │
└─────────────────────────────────────────┘
```

### Phase 4: Dashboard

**After successful login:**

```
┌─────────────────────────────────────────┐
│  DUKA SMART DASHBOARD                   │
├─────────────────────────────────────────┤
│                                         │
│  Good afternoon, John! 👋               │
│                                         │
│  ✅ Account verified                    │
│  📧 Email: john@example.com            │
│  📱 Phone: 0712345678                  │
│  🏪 Business: John's Hair Salon         │
│                                         │
│  [Dashboard] [POS] [Inventory] [...]    │
│                                         │
│  Revenue: KSh 45,000                    │
│  Transactions: 23                       │
│  ...                                    │
│                                         │
└─────────────────────────────────────────┘
```

---

## Email Notifications

### 1. Registration Email

```
From: noreply@dukasmart.com
To: john@example.com
Subject: 🔐 Duka Smart - Verify Your Account

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Hello John,

Welcome to Duka Smart! 🎉

Your account registration is almost complete.
To activate your account, please verify your email address.

YOUR VERIFICATION CODE IS:

    456789

⏰ This code expires in 10 minutes.

DIDN'T REGISTER?
If you didn't create this account, you can safely ignore this email.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Best regards,
The Duka Smart Team

Need help? Contact: support@dukasmart.com
```

### 2. Verification Success Email

```
From: noreply@dukasmart.com
To: john@example.com
Subject: ✅ Account Verified - Welcome to Duka Smart!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Hello John,

Your account has been verified! 🎉

You can now login and start using Duka Smart:

[Login to Duka Smart]

Account Details:
✓ Name: John Kipchoge
✓ Business: John's Hair Salon
✓ Type: Salon
✓ Phone: 0712345678
✓ Email: john@example.com

WHAT'S NEXT?
1. Login with your email/phone + password
2. Set up your inventory
3. Start recording sales
4. Manage payments & suppliers

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Best regards,
The Duka Smart Team

Need help? Visit: help.dukasmart.com
```

### 3. Login Alert Email

```
From: noreply@dukasmart.com
To: john@example.com
Subject: 🔔 New Login - Duka Smart

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Hi John,

We detected a new login to your account:

Device: Web Application
Time: 2024-03-23 14:35:22 UTC
Location: Kenya, Nairobi (Approx)

If this wasn't you, change your password immediately.

[Change Password]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

The Duka Smart Team
```

---

## SMS Notifications

### 1. Registration Code SMS

```
Duka Smart verification code: 456789

This code expires in 10 minutes.
```

### 2. Verification Success SMS

```
✓ Account verified successfully!
Welcome to Duka Smart.
Login now: https://duka.local
```

### 3. Login Alert SMS

```
Duka Smart: New login detected.
If not you, change password immediately.
Visit: https://duka.local/security
```

---

## Verification Code Behavior

### Code Generation

- **Format**: 6 random digits (0-9)
- **Example**: 456789
- **Expiry**: 10 minutes
- **Attempts**: Unlimited (but rate-limited to prevent brute force)

### Code Validation

```
User enters: 456789
Backend checks: Does it match stored code?
- YES: Account activated ✅
- NO: Show error "Invalid code" ❌
- EXPIRED: Show error "Code expired, request new one"
```

### Resend Code

User can request a new code:

- **Cooldown**: 30 seconds between requests (prevents spam)
- **Max requests**: 5 per hour
- **New code sent via**: Email + SMS

---

## Security Features

✅ **6-digit codes** - Hard to guess
✅ **10-minute expiry** - Time-limited
✅ **Rate limiting** - Prevents brute force
✅ **HTTPS only** - Encrypts code in transit
✅ **No code in URL** - Code never exposed in browser history
✅ **Code not logged** - Code not saved in logs
✅ **Account lockout** - After 5 failed attempts, wait 15 min

---

## Troubleshooting for Users

### "I don't see the verification code"

1. **Check Email Spam Folder**
   - Gmail: Click "Spam" folder
   - Outlook: Click "Junk"
   - Check for "Duka Smart" sender

2. **Check SMS Inbox**
   - Look for message starting with "Duka Smart"
   - Check if SMS was blocked by carrier

3. **Request New Code**
   - Click "Resend Code" button
   - Wait for new code

4. **Check Phone/Email in Registration**
   - Make sure you used correct email
   - Make sure phone number is correct

### "Code is invalid"

1. **Make sure you entered all 6 digits**
   - Code format: 123456

2. **Make sure code hasn't expired**
   - Codes expire after 10 minutes
   - Click "Resend Code" for new one

3. **Try again with new code**
   - Request new code
   - Enter it immediately

---

## API Response Examples

### Registration Response

```json
{
  "success": true,
  "message": "Registration successful! Check your email/SMS for verification code.",
  "user": {
    "id": 1,
    "name": "John Kipchoge",
    "email": "john@example.com",
    "phone": "0712345678",
    "business_name": "John's Hair Salon",
    "business_type": "salon",
    "is_verified": false,
    "created_at": "2024-03-23T14:30:00"
  },
  "verification_methods": {
    "email": true,
    "sms": true
  }
}
```

### Verification Response (Success)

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

### Verification Response (Failure)

```json
{
  "success": false,
  "message": "Invalid verification code"
}
```

### Login Response (Verified)

```json
{
  "success": true,
  "message": "Login successful",
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "user": {
    "id": 1,
    "name": "John Kipchoge",
    "is_verified": true,
    "email": "john@example.com",
    "phone": "0712345678"
  }
}
```

### Login Response (Not Verified)

```json
{
  "success": false,
  "message": "Please verify your account first. Check your email for verification code."
}
```

---

## Mobile Responsive Design

### Mobile (< 768px)

```
┌─────────────────────┐
│  DUKA SMART         │
├─────────────────────┤
│                     │
│  Full Name:         │
│  [              ]   │
│                     │
│  Email:             │
│  [              ]   │
│                     │
│  Phone:             │
│  [0712345678   ]    │
│                     │
│  Password:          │
│  [••••••••     ]    │
│                     │
│  Business:          │
│  [              ]   │
│                     │
│  Type:              │
│  [Salon ▼      ]    │
│                     │
│  [ Create Account]  │
│                     │
└─────────────────────┘
```

### Tablet (768px - 1024px)

```
┌─────────────────────────────────┐
│      DUKA SMART REGISTRATION    │
├─────────────────────────────────┤
│                                 │
│  Full Name:      [           ]  │
│  Email:          [           ]  │
│                                 │
│  Phone:          [0712345678]   │
│  Password:       [••••••••••]   │
│                                 │
│  Business:       [           ]  │
│  Type:           [Salon ▼   ]   │
│                                 │
│        [ Create Account ]        │
│                                 │
│  Already have account? Login    │
│                                 │
└─────────────────────────────────┘
```

---

## Summary

✅ Users can register with email or phone  
✅ Verification code sent automatically  
✅ Code can be received via email or SMS  
✅ User verifies account with 6-digit code  
✅ After verification, can login normally  
✅ Email alerts for security events  
✅ Mobile-responsive design  
✅ Secure, rate-limited validation

All implemented and ready to use! 🚀
