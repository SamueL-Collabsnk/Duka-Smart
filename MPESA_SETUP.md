# Duka Smart - M-Pesa Integration Guide

## Current Status

✅ **Simulation Mode**: The app currently simulates M-Pesa payments (generates fake reference codes)
❌ **Real Payments**: To receive actual M-Pesa prompts on customer phones, you need Safaricom integration

---

## What You Need for REAL M-Pesa Payments

### 1. **Safaricom Business Account**

- Register at: https://daraja.safaricom.co.ke/
- Requires valid business credentials
- KES 500/month subscription (approximately)

### 2. **Daraja API Credentials**

After registering, you'll get:

- **Consumer Key** (API credentials)
- **Consumer Secret** (API credentials)
- **Business Short Code** (your merchant code)
- **Test/Sandbox credentials** (for testing before going live)
- **Live credentials** (for real payments)

### 3. **Configuration Files**

Create a `.env` file in `/home/samuel/Desktop/Duka Smart/files(4)/`:

```
MPESA_CONSUMER_KEY=your_consumer_key_here
MPESA_CONSUMER_SECRET=your_consumer_secret_here
MPESA_BUSINESS_SHORTCODE=your_business_code_here
MPESA_PASSKEY=your_passkey_here
MPESA_CALLBACK_URL=https://your_domain/api/payments/mpesa/callback
ENVIRONMENT=sandbox  # Change to 'production' for real payments
```

---

## How It Works (Real Flow)

1. **Customer enters phone number** in POS
2. **App sends request to Safaricom** with amount & phone
3. **Customer sees M-Pesa prompt** on their phone
4. **Customer enters M-Pesa PIN** to authorize
5. **Payment confirmed** → Reference code received
6. **Customer receives SMS** with receipt

---

## Implementation Steps

### Step 1: Get Daraja Credentials

- Visit: https://daraja.safaricom.co.ke/
- Sign up with your business details
- Receive Consumer Key & Consumer Secret
- Note your Business Short Code

### Step 2: Install python-dotenv (Already done ✅)

Your `requirements.txt` already has `python-dotenv==1.0.0`

### Step 3: Create `.env` File

```bash
# In /home/samuel/Desktop/Duka Smart/
touch .env

# Add these credentials:
MPESA_CONSUMER_KEY=your_key_here
MPESA_CONSUMER_SECRET=your_secret_here
MPESA_BUSINESS_SHORTCODE=174379
MPESA_PASSKEY=your_passkey_here
MPESA_CALLBACK_URL=https://yourdomain.com/api/payments/mpesa/callback
ENVIRONMENT=sandbox
```

### Step 4: Update Flask App Configuration

The app will use these credentials automatically.

### Step 5: For Production

- Register your callback URL with Safaricom
- Switch `ENVIRONMENT=production`
- Use real credentials instead of sandbox

---

## For NOW: Recommended Approach

Since you may not have Daraja credentials yet:

### Option A: **Use Simulation** (Current - Good for Testing)

- The app works perfectly in sandbox mode
- Generates fake M-Pesa references
- Good for testing the POS workflow
- No payment actually happens (safe for testing)

### Option B: **Quick Integration** (When Ready)

1. Get Daraja credentials (takes 1-2 business days)
2. Add credentials to `.env`
3. Restart app: `../.venv/bin/python app.py`
4. Real M-Pesa prompts appear on customer phones

### Option C: **Alternative Payment Gateway**

- Jambopay
- Pesapal
- Intasend
  (Same concept, different provider)

---

## Testing M-Pesa (Simulation Mode - What Works Now)

To test without real credentials:

1. Open http://127.0.0.1:5000/
2. Complete onboarding
3. Go to **POS** section
4. Select a product
5. Choose **M-Pesa** as payment method
6. Enter customer phone: `0712345678`
7. Click **Complete Sale**
8. **You'll see**: "M-Pesa confirmed! Ref: MP\*\*\*\*"

This reference is simulated but proves the workflow works!

---

## Next Steps

**Choose one:**

1. **Proceed with simulation** → App is ready to use for training/demo
2. **Get Daraja credentials** → Takes 1-2 days, then real payments work
3. **Use different payment gateway** → Pesapal, Jambopay, etc.

---

## Quick Commands to Get Started

```bash
# Check if app is running
ps aux | grep app.py

# Restart app
cd "/home/samuel/Desktop/Duka Smart/files(4)"
pkill -f app.py
../.venv/bin/python app.py

# Test M-Pesa endpoint (simulation)
curl -X POST -H 'Content-Type: application/json' \
  -d '{"phone":"0712345678","amount":1000,"sale_id":1}' \
  http://127.0.0.1:5000/api/payments/mpesa/stk
```

---

## Summary

**Current State**: ✅ Fully functional POS with simulated M-Pesa
**To Enable Real Payments**: Add Safaricom Daraja credentials to `.env`
**Effort**: 10 minutes (if you have credentials)
**Cost**: KES 500/month with Safaricom

Would you like me to help set up real M-Pesa integration once you have the credentials?
