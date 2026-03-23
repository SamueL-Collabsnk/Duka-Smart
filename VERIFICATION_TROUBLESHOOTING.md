# 🔧 Email & SMS Verification - Troubleshooting Guide

## Problem: Email Verification Code Not Received

### Symptom

User registers successfully but doesn't receive verification email.

### Checklist

#### ✓ Step 1: Verify .env Configuration

```bash
cat /home/samuel/Desktop/Duka Smart/.env | grep EMAIL
```

Should show:

```
EMAIL_SENDER=your-gmail@gmail.com
EMAIL_PASSWORD=abcdefghijklmnop
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

**If missing or blank:**

- Edit `.env` file
- Add Gmail credentials
- Restart app

#### ✓ Step 2: Check if Email is Configured

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python -c "
import os
from dotenv import load_dotenv
load_dotenv('.env')
print('EMAIL_SENDER:', os.environ.get('EMAIL_SENDER'))
print('EMAIL_PASSWORD:', os.environ.get('EMAIL_PASSWORD') and '***' or 'NOT SET')
print('SMTP_SERVER:', os.environ.get('SMTP_SERVER'))
print('SMTP_PORT:', os.environ.get('SMTP_PORT'))
"
```

**Expected output:**

```
EMAIL_SENDER: your-gmail@gmail.com
EMAIL_PASSWORD: ***
SMTP_SERVER: smtp.gmail.com
SMTP_PORT: 587
```

**If not showing values:**

- Your `.env` file might be missing
- Or credentials are not set correctly

#### ✓ Step 3: Test Gmail App Password

Gmail App Password should be **exactly 16 characters** (without spaces).

Get it again:

1. Go to: https://myaccount.google.com/apppasswords
2. Select **Mail** and **Windows Computer**
3. Click **Generate**
4. Copy the 16-character password
5. Update `.env` with exact password

❌ **Common mistakes:**

- Using regular Gmail password instead of App Password
- Including spaces in the 16-character password
- Using password from an old generation

#### ✓ Step 4: Check Gmail 2-Step Verification

Email won't work without 2-Step Verification enabled.

1. Go to: https://myaccount.google.com/security
2. Find **2-Step Verification**
3. Make sure it shows **"On"** (not "Off")
4. If "Off", click to enable it

#### ✓ Step 5: Check App Logs for Email Errors

```bash
tail -100 /home/samuel/Desktop/Duka Smart/files(4)/flask.log | grep -i "email\|smtp\|auth"
```

Look for errors like:

```
SMTP ERROR: Connection refused
AUTH ERROR: Invalid credentials
EMAIL ERROR: Failed to send
```

**Common SMTP errors:**

- `Connection refused` → SMTP_SERVER or SMTP_PORT is wrong
- `Authentication failed` → EMAIL_PASSWORD is wrong
- `421 Service unavailable` → Gmail blocking the connection

#### ✓ Step 6: Check if Email is Actually Being Sent

```bash
tail -50 /home/samuel/Desktop/Duka Smart/files(4)/flask.log | grep -i "registration"
```

Look for:

```
✓ Sending registration email to john@example.com
✓ Email sent successfully
```

Or:

```
✗ Failed to send email
✗ Error: Connection refused
```

#### ✓ Step 7: Check Gmail "Less Secure Apps" Setting

Even with App Password, Gmail might block connections.

1. Go to: https://myaccount.google.com/lesssecureapps
2. Make sure **"Allow less secure apps"** is **ON** (not Off)
3. If it says this setting was removed:
   - You have 2-Step Verification enabled (correct! ✅)
   - App Password is required (which you have)
   - Everything should work

#### ✓ Step 8: Test SMTP Connection Manually

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python -c "
import smtplib
from dotenv import load_dotenv
import os

load_dotenv()

email = os.environ.get('EMAIL_SENDER')
password = os.environ.get('EMAIL_PASSWORD')
smtp_server = os.environ.get('SMTP_SERVER')
smtp_port = int(os.environ.get('SMTP_PORT', 587))

print(f'Testing SMTP connection to {smtp_server}:{smtp_port}')
print(f'Email: {email}')

try:
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls()
    print('✓ TLS connection OK')

    server.login(email, password)
    print('✓ Authentication OK')

    server.quit()
    print('✓ SMTP Connection successful!')
except Exception as e:
    print(f'✗ Error: {e}')
"
```

**Expected output:**

```
✓ TLS connection OK
✓ Authentication OK
✓ SMTP Connection successful!
```

**If error appears, check:**

- `Connection refused` → Firewall blocking port 587
- `Authentication failed` → Wrong email/password
- `timeout` → Network issue or SMTP server down

---

## Problem: SMS Verification Code Not Received

### Symptom

User registers but doesn't receive SMS code.

### Checklist

#### ✓ Step 1: Check if SMS is Enabled

```bash
cat /home/samuel/Desktop/Duka Smart/.env | grep AFRICATALKING
```

Should show:

```
AFRICATALKING_API_KEY=your-api-key-here
AFRICATALKING_USERNAME=sandbox
```

**If missing or empty:**

- Sign up at https://africastalking.com/
- Get API Key from dashboard
- Add to `.env` file
- Restart app

#### ✓ Step 2: Verify AfricasTalking API Key

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python -c "
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get('AFRICATALKING_API_KEY')
username = os.environ.get('AFRICATALKING_USERNAME')

print('API Key:', api_key and '***' or 'NOT SET')
print('Username:', username or 'NOT SET')
print('Status:', '✓ Configured' if api_key and username else '✗ Not configured')
"
```

**Expected:**

```
✓ Configured
```

#### ✓ Step 3: Check if You're in Sandbox or Production

```bash
cat /home/samuel/Desktop/Duka Smart/.env | grep AFRICATALKING_USERNAME
```

**If showing `sandbox`:**

- You're in TEST mode
- SMS messages are **NOT actually sent** (simulated)
- Check server logs instead
- To send real SMS: Contact AfricasTalking support to move to production

**If showing your business name:**

- You're in PRODUCTION mode
- Real SMS should be sent
- Make sure you have credit/balance

#### ✓ Step 4: Check AfricasTalking Account Balance

1. Go to: https://africastalking.com/
2. Log in to dashboard
3. Check **Account Balance**
4. If balance is 0: Add credit to account
5. SMS costs money per message

**In sandbox mode:** Balance doesn't matter, SMS is simulated

#### ✓ Step 5: Check Server Logs for SMS Errors

```bash
tail -100 /home/samuel/Desktop/Duka Smart/files(4)/flask.log | grep -i "sms\|africatalking"
```

Look for:

```
✓ SMS sent successfully to 0712345678
✗ SMS Error: Insufficient balance
✗ SMS Error: Invalid API key
```

#### ✓ Step 6: Test AfricasTalking Connection

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python -c "
try:
    import africastalking
    from dotenv import load_dotenv
    import os

    load_dotenv()
    api_key = os.environ.get('AFRICATALKING_API_KEY')
    username = os.environ.get('AFRICATALKING_USERNAME')

    if not api_key:
        print('✗ AFRICATALKING_API_KEY not set')
    else:
        africastalking.initialize(username=username, api_key=api_key)
        sms = africastalking.SMS
        print('✓ AfricasTalking SMS initialized')
        print(f'✓ Username: {username}')
        print('✓ Ready to send SMS')
except ImportError:
    print('✗ africastalking module not installed')
except Exception as e:
    print(f'✗ Error: {e}')
"
```

**Expected for sandbox:**

```
✓ AfricasTalking SMS initialized
✓ Username: sandbox
✓ Ready to send SMS
```

#### ✓ Step 7: Understand Sandbox vs Production

**SANDBOX MODE** (Default - for testing)

```
AFRICATALKING_USERNAME=sandbox
```

- SMS messages are **NOT sent to real phones**
- No money charged
- Good for testing the system
- Check server logs for "sent" messages
- Use this for development

**PRODUCTION MODE** (Real SMS)

```
AFRICATALKING_USERNAME=your_business_name
```

- SMS messages **ARE sent to real phones**
- Money charged per message
- Requires account upgrade with AfricasTalking
- Requires credit/balance in account
- Use this for live application

**To switch to production:**

1. Contact AfricasTalking support
2. Request move from sandbox to production
3. Update `.env`: Change `AFRICATALKING_USERNAME=sandbox` to your business username
4. Add credit to account
5. Restart app

#### ✓ Step 8: Check Phone Number Format

SMS might not be sent if phone number is invalid.

**Valid formats:**

```
0712345678        (Kenya: 10 digits starting with 0)
254712345678      (Kenya: 12 digits starting with 254)
+254712345678     (International format)
```

**Invalid formats:**

```
712345678         (Missing leading 0 or 254)
07 1234 5678      (Spaces)
254-712-345-678   (Dashes)
```

The app should automatically convert `0712345678` to `254712345678`.

---

## Problem: Verification Code is Expired

### Symptom

User tries to verify but gets "Code expired" error.

### Cause

Verification codes expire after **10 minutes**.

### Solution

1. User clicks **"Resend Code"** button
2. New code sent via email/SMS
3. User enters new code within 10 minutes

---

## Problem: Verification Code is Invalid

### Symptom

User enters code but gets "Invalid code" error.

### Checklist

#### ✓ Check User Entered Correct Code

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python -c "
from models import User
from app import app

with app.app_context():
    user = User.query.order_by(User.id.desc()).first()
    if user:
        print(f'User: {user.name}')
        print(f'Stored Code: {user.verification_code}')
        print(f'Code Expiry: {user.verification_code_expiry}')
"
```

This shows the code stored in database. User should enter exactly this code.

#### ✓ Check Code Hasn't Expired

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python -c "
from models import User
from app import app
from datetime import datetime

with app.app_context():
    user = User.query.order_by(User.id.desc()).first()
    if user:
        expiry = user.verification_code_expiry
        now = datetime.utcnow()
        expired = now > expiry
        print(f'Current Time: {now}')
        print(f'Code Expiry: {expiry}')
        print(f'Expired: {expired}')
        if expired:
            print('✗ Code has expired. Request new code.')
        else:
            mins_left = (expiry - now).seconds // 60
            print(f'✓ Code valid for {mins_left} more minutes')
"
```

#### ✓ Check for Case Sensitivity

Codes should be **numeric only**: `456789`

**Correct:**

```
456789
```

**Incorrect:**

```
456789 (with space)
456 789 (with space)
456789a (with letter)
```

---

## Problem: Resend Code Button Not Working

### Symptom

User clicks "Resend Code" but nothing happens.

### Checklist

#### ✓ Check Rate Limiting

The system prevents code resend too frequently.

**Rate limits:**

- Can't resend within 30 seconds of last request
- Maximum 5 resend requests per hour per user

**Solution:**

- Wait 30 seconds before clicking again
- Or wait until next hour if max resends reached

#### ✓ Check Server Logs

```bash
tail -50 /home/samuel/Desktop/Duka Smart/files(4)/flask.log | grep -i "resend"
```

Look for error messages.

#### ✓ Check if Email/SMS Services are Configured

If no email or SMS service configured, resend might not work.

See previous sections to configure email or SMS.

---

## Problem: User Can't Login Even After Verification

### Symptom

Account is verified, but login says "Invalid credentials".

### Checklist

#### ✓ Check User is Actually Verified

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python -c "
from models import User
from app import app

with app.app_context():
    user = User.query.filter_by(phone='0712345678').first()
    if user:
        print(f'User: {user.name}')
        print(f'Is Verified: {user.is_verified}')
    else:
        print('User not found')
"
```

#### ✓ Check Password

Make sure password is entered exactly as it was set during registration.

Passwords are **case-sensitive:**

```
Correct: MyPassword123
Incorrect: mypassword123
```

#### ✓ Check Phone/Email Format

Try both phone and email formats:

```
Login with phone: 0712345678
Login with email: john@example.com
```

---

## Testing Email & SMS Locally (Without Real Credentials)

### Test Mode 1: Print to Console

Edit `files(4)/auth_service.py`:

```python
@staticmethod
def send_registration_email(email, name, code):
    print(f"📧 EMAIL TO: {email}")
    print(f"📧 CODE: {code}")
    return True, "Email sent (test mode)"
```

Then check the **terminal output** for the code instead of checking email.

### Test Mode 2: Save to File

```python
@staticmethod
def send_registration_email(email, name, code):
    with open('/tmp/verification_codes.txt', 'a') as f:
        f.write(f"{email}: {code}\n")
    return True, "Email sent (test mode)"
```

Then check the file:

```bash
cat /tmp/verification_codes.txt
```

---

## Complete Debug Checklist

Use this comprehensive checklist to debug email/SMS issues:

### Email Issues

- [ ] `.env` file exists and has EMAIL_SENDER + EMAIL_PASSWORD
- [ ] Gmail 2-Step Verification is enabled
- [ ] Gmail App Password is 16 characters (copied without spaces)
- [ ] Gmail "Less Secure Apps" is allowed (if available)
- [ ] SMTP settings are correct (smtp.gmail.com:587)
- [ ] Server logs show "Email sent successfully"
- [ ] Manual SMTP test passes: `python test_smtp.py`
- [ ] Email is not in Spam/Junk folder
- [ ] Email account is not reaching sending limit

### SMS Issues

- [ ] `.env` file has AFRICATALKING_API_KEY + AFRICATALKING_USERNAME
- [ ] AfricasTalking account is created and verified
- [ ] In sandbox mode: Check server logs for code
- [ ] In production mode: Account has credit balance
- [ ] Phone number is in correct format (0712345678 or 254712345678)
- [ ] API Key is correct (copy-paste from dashboard, not truncated)
- [ ] AfricasTalking service is not down (check their status page)

### General Issues

- [ ] App is restarted after .env changes
- [ ] User entered full 6-digit code (no spaces)
- [ ] Code hasn't expired (10-minute limit)
- [ ] Check for rate limiting (30-second between resends)
- [ ] Check database: Code is actually stored
- [ ] Check logs: No errors during registration

---

## Support Resources

**Gmail Help:**

- https://support.google.com/mail/
- https://support.google.com/accounts/answer/185833 (App Passwords)

**AfricasTalking Help:**

- https://africastalking.com/sms/documentation
- https://africastalking.com/help

**General Email Setup:**

- SMTP: `smtp.gmail.com`
- Port: `587`
- Encryption: `TLS`

**Test Tools:**

```bash
# Test SMTP
python -c "
import smtplib
server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
print('SMTP OK')
"

# Test SMS
python -c "
import africastalking
print('AfricasTalking OK')
"
```

---

## Quick Fix Checklist

**Email not working?**

1. Check EMAIL_SENDER in .env
2. Check EMAIL_PASSWORD in .env
3. Restart app
4. Check spam folder

**SMS not working?**

1. Check AFRICATALKING_API_KEY in .env
2. Check AFRICATALKING_USERNAME in .env
3. Check if in sandbox or production mode
4. Restart app

**Code expired?**

- Request new code (expires in 10 min)

**Code invalid?**

- Enter exactly 6 digits
- No spaces or letters
- Check server logs for stored code

**Can't login?**

- Check if account is verified
- Check phone/email format
- Try both phone and email

---

✨ **Most issues are solved by restarting the app after updating `.env`!**

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
pkill -f app.py
../.venv/bin/python app.py
```

Then try registering again. 🚀
