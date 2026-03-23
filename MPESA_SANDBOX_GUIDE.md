# 🚀 M-Pesa Sandbox Configuration Guide

**Status**: 🟢 **SANDBOX MODE CONFIGURED**  
**Date**: March 24, 2026  
**Environment**: Testing

---

## ✅ What's Been Set Up

Your `.env` file now has M-Pesa sandbox configuration:

```env
# M-Pesa Sandbox Configuration
MPESA_CONSUMER_KEY=sandbox-consumer-key-placeholder
MPESA_CONSUMER_SECRET=sandbox-consumer-secret-placeholder
MPESA_BUSINESS_SHORTCODE=174379
MPESA_PASSKEY=bfb279f9aa9bdbcf158e97dd71a467cd2e0ff47d83249d1b2e08987c1d82f7d9
MPESA_CALLBACK_URL=https://yourdomain.com/api/payments/mpesa/callback
ENVIRONMENT=sandbox
```

---

## 🎯 Three Setup Options

### Option 1: Test with Placeholder Keys (Recommended for Now)

**Current Setup** - Use the sandbox credentials already in `.env`

- ✅ Simulates M-Pesa payments
- ✅ Good for UI/workflow testing
- ✅ No real API calls needed
- ✅ Perfect for development

### Option 2: Get Real Sandbox Keys from Safaricom

**Recommended for Testing** - Get actual test credentials

- ✅ Real API integration testing
- ✅ Test with actual Safaricom sandbox
- ✅ Prepare for production
- ⏳ Takes 1-2 days to get credentials

### Option 3: Go Direct to Production

**For Live Payments** - Skip sandbox, go live

- ✅ Accept real M-Pesa payments
- ✅ Real customer transactions
- ❌ More complex setup
- ❌ Costs money (KES 500/month)

---

## 📋 How to Get Real Sandbox Credentials (Option 2)

### Step 1: Register on Safaricom Developer Portal

```
Website: https://developer.safaricom.co.ke/
1. Click "Sign Up"
2. Enter your email
3. Create password
4. Verify email
5. Login
```

### Step 2: Create a New Application

```
In Developer Portal:
1. Go to "My Apps"
2. Click "Create New App"
3. App Name: "Duka Smart POS"
4. Select: "Mpesa Express"
5. Create
```

### Step 3: Get Your Sandbox Credentials

After creating the app, you'll see:

- **Consumer Key** - Copy this
- **Consumer Secret** - Copy this
- **Shortcode** - 174379 (standard for sandbox)
- **Passkey** - bfb279f9aa9bdbcf158e97dd71a467cd2e0ff47d83249d1b2e08987c1d82f7d9 (standard)

### Step 4: Provide to Me

Once you have them, just give me:

- Consumer Key
- Consumer Secret

(I'll update your `.env`)

---

## 🧪 Testing M-Pesa Sandbox

### Test Phone Numbers (Sandbox Only)

These numbers work ONLY in Safaricom sandbox:

```
254708374149
254708374150
254708374151
254708374152
254708374153
```

### How Sandbox STK Push Works:

1. User enters test phone number
2. System sends STK (SIM Toolkit) request to Safaricom
3. **Your simulator phone** shows M-Pesa prompt
4. You enter test PIN
5. Payment succeeds
6. Callback received

### Test Amounts

- Any amount can be used (test credits)
- No real money involved
- Instant response

---

## 📱 Current Implementation

### What's Working:

✅ Payment recording  
✅ Payment database storage  
✅ Payment history  
✅ Cash payments  
✅ M-Pesa simulation

### M-Pesa Features Ready:

✅ STK Push API endpoint  
✅ Payment verification  
✅ Callback handling  
✅ Reference code generation

---

## 🔄 Update Your Keys

When you have real sandbox credentials from Safaricom, just tell me:

```
Consumer Key: Your-Key-Here
Consumer Secret: Your-Secret-Here
```

I'll update the `.env` file immediately:

```env
MPESA_CONSUMER_KEY=Your-Key-Here
MPESA_CONSUMER_SECRET=Your-Secret-Here
```

---

## 📊 Sandbox vs Production Comparison

| Feature          | Sandbox (Now)    | Production (Later)  |
| ---------------- | ---------------- | ------------------- |
| **Cost**         | Free             | KES 500/month       |
| **Test Numbers** | 254708374149...  | Real numbers        |
| **API Keys**     | Placeholder/Test | Real from Safaricom |
| **Money**        | Fake (testing)   | Real KES            |
| **Environment**  | `sandbox`        | `production`        |
| **Use Case**     | Development      | Live customers      |

---

## 🚀 Transition to Production

When ready for REAL payments (later):

### Step 1: Get Production Credentials

- Apply for production on Safaricom portal
- Provide business documents
- Get production Consumer Key & Secret
- Get real Business Shortcode
- Get real Passkey

### Step 2: Update .env

```env
MPESA_CONSUMER_KEY=your-real-production-key
MPESA_CONSUMER_SECRET=your-real-production-secret
MPESA_BUSINESS_SHORTCODE=your-real-shortcode
ENVIRONMENT=production
```

### Step 3: Test with Real Numbers

- Use actual Kenyan phone numbers
- Process test transactions
- Monitor for errors

### Step 4: Go Live

- Announce to customers
- Start accepting real M-Pesa payments
- Monitor transactions

---

## 💻 Testing Endpoints

### Test M-Pesa Payment (API)

```bash
curl -X POST http://127.0.0.1:5000/api/payments/mpesa/stk \
  -H "Content-Type: application/json" \
  -d '{
    "phone": "254708374149",
    "amount": 1000,
    "sale_id": 1
  }'
```

### Expected Response:

```json
{
  "success": true,
  "mpesa_ref": "MPXXXXXXXX",
  "message": "Payment of KSh 1,000 received from 254708374149",
  "payment": {
    "id": 1,
    "amount": 1000,
    "method": "mpesa",
    "status": "completed",
    "mpesa_ref": "MPXXXXXXXX"
  }
}
```

---

## 📝 Your Current Configuration

✅ **MPESA_BUSINESS_SHORTCODE**: 174379 (sandbox standard)  
✅ **MPESA_PASSKEY**: bfb279f9aa9bdbcf158e97dd71a467cd2e0ff47d83249d1b2e08987c1d82f7d9 (sandbox standard)  
✅ **ENVIRONMENT**: sandbox  
⏳ **CONSUMER_KEY**: Placeholder (replace with real)  
⏳ **CONSUMER_SECRET**: Placeholder (replace with real)

---

## ❓ What You Need to Do

### Option A: Continue with Current Setup (Recommended Now)

- ✅ Use placeholder keys for now
- ✅ Test the UI and workflow
- ✅ No changes needed
- Later: Get real credentials from Safaricom

### Option B: Get Real Sandbox Keys (Recommended for Testing)

- [ ] Go to https://developer.safaricom.co.ke/
- [ ] Create account (free)
- [ ] Create app (free)
- [ ] Copy Consumer Key
- [ ] Copy Consumer Secret
- [ ] Share with me
- I'll update your `.env`

### Option C: Skip to Production (Advanced)

- Apply for production credentials
- Follow production setup
- Start accepting real payments

---

## 🔗 Useful Links

**Safaricom Developer Portal**: https://developer.safaricom.co.ke/  
**M-Pesa API Documentation**: https://developer.safaricom.co.ke/apis  
**STK Push Integration**: https://developer.safaricom.co.ke/documentation  
**Daraja API**: https://daraja.safaricom.co.ke/

---

## ✅ Your Setup Summary

**Current State**: 🟢 M-Pesa Sandbox Configured  
**Mode**: Testing  
**Payment Simulation**: Working  
**Real API Keys**: Needed (optional)  
**Production Ready**: After adding real credentials

---

## 🎯 Next Steps

**Choose your path:**

1. **Keep Testing** (Now)
   - Use current placeholder keys
   - Test M-Pesa workflow
   - UI verification

2. **Get Real Sandbox Keys** (Recommended)
   - Register at Safaricom
   - Get Consumer Key/Secret
   - I'll update .env
   - Test real API

3. **Go to Production** (Later)
   - Get production credentials
   - Update .env to production
   - Start real payments

---

**Ready to test M-Pesa?**  
Current setup is ready to go. Just let me know your preference above! ✅
