# Email & SMS Verification Setup Guide for Duka Smart

## 🔴 Why You're Not Receiving Verification Codes

The system is configured but **credentials are not set up**. The app needs:

1. **Email credentials** (Gmail, SendGrid, Mailgun, etc.)
2. **SMS credentials** (AfricasTalking, Twilio, Nexmo, etc.)

---

## ✅ QUICK SETUP (5 minutes)

### Step 1: Get Gmail App Password (EASIEST)

**Why Gmail?** Free, reliable, works everywhere

**Steps:**

1. Go to: https://myaccount.google.com/security
2. Enable **2-Step Verification** (if not already done)
3. Go to: https://myaccount.google.com/apppasswords
4. Select **Mail** and **Windows Computer** (or your device)
5. Copy the 16-character password

**Result:** You'll get something like: `abcd efgh ijkl mnop`

### Step 2: Create `.env` File

In `/home/samuel/Desktop/Duka Smart/`:

```bash
touch .env
```

**Add these lines:**

```env
SECRET_KEY=duka-smart-secret-key-2024-change-me

# EMAIL - Using Gmail
EMAIL_SENDER=your-gmail@gmail.com
EMAIL_PASSWORD=abcd efgh ijkl mnop
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# SMS - Using AfricasTalking (for Kenya/Africa)
AFRICATALKING_API_KEY=your_api_key_here
AFRICATALKING_USERNAME=your_username_here
```

### Step 3: Get AfricasTalking API Key (FREE TIER AVAILABLE)

**Why AfricasTalking?** Perfect for Kenya, easy setup

**Steps:**

1. Go to: https://africastalking.com/
2. Sign up (free account)
3. Complete profile verification (2-3 minutes)
4. Go to API dashboard
5. Copy your **API Key** and **Username**

**Alternative:** If you prefer different SMS provider, see options below

### Step 4: Restart the App

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
pkill -f app.py  # Stop current server
../.venv/bin/python app.py  # Start with new credentials
```

### Step 5: Test Registration

1. Open: http://127.0.0.1:5000/
2. Click **"Don't have an account? Register"**
3. Fill in:
   - **Name:** John Doe
   - **Email:** your-email@gmail.com
   - **Phone:** 0712345678
   - **Password:** SecurePassword123
4. Click **Register**
5. Check your email for verification code
6. Enter code to verify

✅ **Done!** Emails and SMS now working.

---

## 📧 Email Providers (Choose One)

### Option 1: Gmail (RECOMMENDED) ✅

**Cost:** FREE
**Time to setup:** 5 minutes
**How:**

1. Enable 2-Step Verification: https://myaccount.google.com/security
2. Get App Password: https://myaccount.google.com/apppasswords
3. Add to `.env`:

```env
EMAIL_SENDER=your-gmail@gmail.com
EMAIL_PASSWORD=your-16-char-app-password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

### Option 2: SendGrid

**Cost:** 100 free emails/day
**Time to setup:** 10 minutes
**How:**

1. Sign up: https://sendgrid.com/
2. Verify email address
3. Create API Key
4. Add to `.env`:

```env
EMAIL_SENDER=noreply@yourdomain.com
EMAIL_PASSWORD=SG.your-sendgrid-api-key
SMTP_SERVER=smtp.sendgrid.net
SMTP_PORT=587
```

### Option 3: Mailgun

**Cost:** First 1,250 emails free/month
**Time to setup:** 10 minutes
**How:**

1. Sign up: https://www.mailgun.com/
2. Verify domain
3. Get SMTP credentials
4. Add to `.env`:

```env
EMAIL_SENDER=noreply@yourdomain.mailgun.org
EMAIL_PASSWORD=your-mailgun-password
SMTP_SERVER=smtp.mailgun.org
SMTP_PORT=587
```

### Option 4: Office 365

**Cost:** FREE (if you have Office 365)
**Time to setup:** 5 minutes
**How:**

1. Use your Office 365 email
2. Enable 2-Step Verification
3. Create App Password
4. Add to `.env`:

```env
EMAIL_SENDER=your-office365@company.com
EMAIL_PASSWORD=your-app-password
SMTP_SERVER=smtp.office365.com
SMTP_PORT=587
```

---

## 📱 SMS Providers (Choose One)

### Option 1: AfricasTalking (BEST FOR KENYA) ✅

**Cost:** Free test credits ($0.50/SMS after testing)
**Time to setup:** 5 minutes
**Coverage:** Kenya, Tanzania, Uganda, Rwanda, Ghana, Nigeria, etc.
**How:**

1. Sign up: https://africastalking.com/
2. Verify profile (2-3 minutes)
3. Get API Key from dashboard
4. Add to `.env`:

```env
AFRICATALKING_API_KEY=your-api-key
AFRICATALKING_USERNAME=your-username
```

### Option 2: Twilio

**Cost:** Free trial with $15 credit
**Time to setup:** 10 minutes
**Coverage:** Global (USA, UK, Kenya, etc.)
**How:**

1. Sign up: https://www.twilio.com/
2. Verify phone number
3. Get Account SID and Auth Token
4. Buy Kenyan phone number
5. Add to `.env`:

```env
TWILIO_ACCOUNT_SID=your-account-sid
TWILIO_AUTH_TOKEN=your-auth-token
TWILIO_PHONE_NUMBER=+1234567890
```

### Option 3: Nexmo (Vonage)

**Cost:** Free trial with €2 credit
**Time to setup:** 10 minutes
**Coverage:** Global
**How:**

1. Sign up: https://dashboard.nexmo.com/
2. Verify phone number
3. Get API Key and Secret
4. Add to `.env`:

```env
NEXMO_API_KEY=your-api-key
NEXMO_API_SECRET=your-api-secret
NEXMO_FROM_NUMBER=Duka Smart
```

---

## 🧪 Test Your Configuration

### Test Email Sending

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python3 << 'EOF'
from auth_service import NotificationService
success, msg = NotificationService.send_email(
    "your-email@gmail.com",
    "Test Subject",
    "<h1>Test Email</h1>",
    "Test email body"
)
print(f"Success: {success}, Message: {msg}")
EOF
```

### Test SMS Sending

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python3 << 'EOF'
from auth_service import NotificationService
success, msg = NotificationService.send_sms(
    "0712345678",
    "Test message from Duka Smart"
)
print(f"Success: {success}, Message: {msg}")
EOF
```

---

## 🔧 Troubleshooting

### Problem: "Email service not available"

**Solution:** Install required packages

```bash
cd "/home/samuel/Desktop/Duka Smart"
.venv/bin/pip install secure-smtplib
```

### Problem: "Failed to send email: SMTP connection failed"

**Likely causes:**

1. Wrong SMTP server
2. Wrong port
3. Gmail needs "App Password" (not regular password)
4. Firewall blocking SMTP

**Fix:**

- For Gmail: Get App Password (not your regular password)
- Check firewall settings
- Test SMTP connection manually

### Problem: "SMS service not available"

**Solution:** Install AfricasTalking

```bash
cd "/home/samuel/Desktop/Duka Smart"
.venv/bin/pip install africastalking
```

### Problem: "Failed to send SMS: Invalid credentials"

**Solution:**

1. Verify API Key in `.env`
2. Check AfricasTalking dashboard
3. Ensure test mode is enabled

### Problem: Verification code not working

**Solution:** The code must be exactly 6 digits

```bash
# Check received code format
# It should look like: 123456
```

---

## 📋 Verification Code Workflow

### Registration Flow:

```
User Registration
    ↓
Generate 6-digit code (e.g., 345678)
    ↓
Send via Email + SMS
    ↓
User receives code
    ↓
User enters code in verification page
    ↓
Account verified ✅
    ↓
User can login
```

### Verification Code Details:

- **Format:** 6 digits (000000-999999)
- **Lifetime:** 24 hours
- **Delivery:** Email + SMS simultaneously
- **Resend:** Available after 1 minute
- **Max attempts:** 5 wrong tries = account locked for 1 hour

---

## 🚀 After Setup

### Email Template Example:

```
Subject: Welcome to Duka Smart - Verify Your Email

Hi John,

Thank you for registering with Duka Smart. Your verification code is:

345678

This code will expire in 24 hours.
```

### SMS Template Example:

```
Welcome to Duka Smart! Your verification code is: 345678. This code expires in 24 hours.
```

---

## 🎯 Production Checklist

- [ ] Email credentials configured in `.env`
- [ ] SMS credentials configured in `.env`
- [ ] `.env` file added to `.gitignore` (never commit credentials)
- [ ] Tested email sending
- [ ] Tested SMS sending
- [ ] Tested complete registration flow
- [ ] All users receiving verification codes
- [ ] Users can verify and login

---

## 💡 Pro Tips

1. **Use Gmail for testing** - Free, no setup required (app password only)
2. **Use AfricasTalking for SMS in Kenya** - Cheapest, fastest for local numbers
3. **Test with real numbers** - Use your actual email/phone first
4. **Keep `.env` secure** - Never commit it to git
5. **Monitor costs** - Some SMS providers charge per message
6. **Have backup provider** - Keep alternative email/SMS option ready

---

## 📞 Support

If verification codes aren't arriving:

1. **Check `.env` file exists** and has correct credentials
2. **Check server logs** for error messages:
   ```bash
   tail -50 flask_auth.log
   ```
3. **Test credentials manually** using test scripts above
4. **Check email/SMS provider dashboard** for failed sends
5. **Verify phone number format** - Must be international (+254... or 254...)

---

## Next Steps

1. **Copy `.env.example` to `.env`**
2. **Fill in your email credentials**
3. **Fill in your SMS credentials**
4. **Restart Flask app**
5. **Test registration** with your real email/phone
6. **Verify you receive code**
7. **Complete registration**

**You're all set! 🎉**
