# 🚀 QUICK START: Enable Email Verification in 5 Minutes

## Step 1: Get Gmail App Password (2 minutes)

### 1a. Go to Google Account

- Open: https://myaccount.google.com/
- Sign in with your Gmail account

### 1b. Enable 2-Step Verification (if needed)

- Click **Security** (left sidebar)
- Find **2-Step Verification**
- If not enabled, click **Enable 2-Step Verification**
- Follow the steps (verify with phone)

### 1c. Get App Password

- Go to: https://myaccount.google.com/apppasswords
- Select **Mail** in first dropdown
- Select **Windows Computer** in second dropdown (or your device type)
- Click **Generate**
- **Copy the 16-character password** (without spaces): `abcdefghijklmnop`

---

## Step 2: Update .env File (2 minutes)

Edit `/home/samuel/Desktop/Duka Smart/.env`:

**Replace these lines:**

### BEFORE:

```env
EMAIL_SENDER=your-gmail@gmail.com
EMAIL_PASSWORD=your-app-specific-password-here
```

### AFTER:

```env
EMAIL_SENDER=your-actual-gmail@gmail.com
EMAIL_PASSWORD=abcdefghijklmnop
```

**Example:**

```env
EMAIL_SENDER=samuel.kipchoge@gmail.com
EMAIL_PASSWORD=abcdefghijklmnop
```

---

## Step 3: Restart the Flask App (1 minute)

### Stop current server:

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
pkill -f app.py
```

### Start new server:

```bash
../.venv/bin/python app.py
```

Wait for message: `Running on http://127.0.0.1:5000/`

---

## Step 4: Test Registration (Optional but Recommended)

### In Terminal:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{
    "name":"Test User",
    "email":"your-email@gmail.com",
    "phone":"0712345678",
    "password":"TestPass123",
    "business_name":"Test Shop",
    "business_type":"Salon"
  }' \
  http://127.0.0.1:5000/api/auth/register
```

### Expected Response:

```json
{
  "success": true,
  "message": "Registration successful",
  "user": {
    "id": 1,
    "name": "Test User",
    "email": "your-email@gmail.com",
    "phone": "0712345678"
  }
}
```

### Check Email:

- Look for email from: `your-gmail@gmail.com`
- Subject: "Welcome to Duka Smart - Verify Your Email"
- Get the 6-digit code

---

## Step 5: Verify in Browser

1. Open: http://127.0.0.1:5000/
2. Click **"Don't have an account? Register"**
3. Fill in the form:
   - **Full Name:** Your Name
   - **Email:** your-email@gmail.com
   - **Phone:** 0712345678
   - **Business Name:** Your Shop Name
   - **Password:** YourPassword123
4. Click **Register**
5. You should see: "Check your email for verification code"
6. **Check your Gmail inbox** for the code
7. Enter the 6-digit code
8. Account verified! ✅

---

## ✅ Email Verification Working?

### If YES ✅

Great! Email is working. You can now add SMS verification too.

**To add SMS:** Follow the "Add SMS Verification" section below.

### If NO ❌

Check these things:

1. **Is `.env` saved?**

   ```bash
   cat "/home/samuel/Desktop/Duka Smart/.env" | grep EMAIL_SENDER
   ```

   Should show your Gmail

2. **Did you restart the server?**

   ```bash
   ps aux | grep "app.py"
   ```

   Should show running process

3. **Is app.py reading .env?**

   ```bash
   cd "/home/samuel/Desktop/Duka Smart/files(4)"
   python3 -c "import os; from dotenv import load_dotenv; load_dotenv('../.env'); print(os.getenv('EMAIL_SENDER'))"
   ```

   Should print your Gmail

4. **Check server logs:**
   ```bash
   tail -50 flask_auth.log
   ```
   Look for error messages

---

## Optional: Add SMS Verification

### 1. Sign up with AfricasTalking

- Go to: https://africastalking.com/
- Create account
- Verify email (1 minute)
- Go to API dashboard
- Copy **API Key** and **Username**

### 2. Update .env

```env
AFRICATALKING_API_KEY=your-api-key-here
AFRICATALKING_USERNAME=your-username-here
```

### 3. Restart App

```bash
pkill -f app.py
cd "/home/samuel/Desktop/Duka Smart/files(4)"
../.venv/bin/python app.py
```

✅ **SMS verification enabled!**

---

## Troubleshooting

| Problem                       | Solution                                           |
| ----------------------------- | -------------------------------------------------- |
| "Email not received"          | Check spam folder, verify email in .env is correct |
| "Wrong password"              | Use App Password (not regular Gmail password)      |
| "SMTP connection failed"      | Restart Flask app, check internet connection       |
| "Email service not available" | Restart Flask app to load .env                     |
| "Credentials not configured"  | Check EMAIL_SENDER and EMAIL_PASSWORD in .env      |

---

## Commands to Verify Setup

### Check if .env exists:

```bash
ls -la "/home/samuel/Desktop/Duka Smart/.env"
```

### View .env content:

```bash
cat "/home/samuel/Desktop/Duka Smart/.env"
```

### Check if server is running:

```bash
ps aux | grep app.py
```

### View server logs:

```bash
cd "/home/samuel/Desktop/Duka Smart/files(4)"
tail -f nohup.out
```

---

## Next Steps

1. ✅ Get Gmail App Password
2. ✅ Update `.env` with your credentials
3. ✅ Restart Flask app
4. ✅ Test registration
5. ✅ Verify email received
6. ✅ (Optional) Add SMS with AfricasTalking

**That's it! Your email verification is now live.** 🎉

Need help? Read `EMAIL_SMS_SETUP.md` for detailed guide.
