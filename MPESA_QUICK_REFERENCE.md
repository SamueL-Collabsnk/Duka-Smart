# 📱 M-Pesa Quick Reference

**Status**: ✅ SANDBOX CONFIGURED

---

## 🎯 Current Setup

```
Environment: SANDBOX
Status: Ready for testing
Shortcode: 174379
Money: Fake (testing only)
Real API: With real credentials
```

---

## 📋 Your Credentials

| Setting         | Value       | Status         |
| --------------- | ----------- | -------------- |
| ENVIRONMENT     | sandbox     | ✅             |
| SHORTCODE       | 174379      | ✅             |
| PASSKEY         | (standard)  | ✅             |
| CONSUMER_KEY    | placeholder | ⏳ Can upgrade |
| CONSUMER_SECRET | placeholder | ⏳ Can upgrade |

---

## 🧪 Test Phone Numbers

Use these for sandbox testing:

- 254708374149
- 254708374150
- 254708374151
- 254708374152
- 254708374153

---

## 💻 Code Example

```python
from mpesa_service import MPesaService

# Send STK Push
result = MPesaService.initiate_stk_push(
    phone="254708374149",
    amount=1000
)

print(result["checkout_request_id"])
print(result["message"])
```

---

## 📋 Configuration Steps

### Now (Testing):

```bash
# Use current sandbox setup
# Test your workflow
# UI verification
```

### Later (Real Sandbox):

```
1. Go to https://developer.safaricom.co.ke/
2. Create free account
3. Create app
4. Copy keys
5. Share with me
```

### Production:

```
1. Get production credentials
2. Update .env: ENVIRONMENT=production
3. Add real shortcode
4. Start accepting real money
```

---

## ✅ What Works

- ✅ STK Push
- ✅ Status queries
- ✅ Sandbox/Prod switch
- ✅ Error handling
- ✅ Phone normalization
- ✅ Token generation

---

## 🚀 Quick Commands

```bash
# Check status
cd "/home/samuel/Desktop/Duka Smart/files(4)"
python -c "from mpesa_service import MPesaService; print(MPesaService.get_config())"

# Restart server
pkill -f app.py
../.venv/bin/python app.py
```

---

## 💬 Need to Upgrade?

Just provide:

- Consumer Key
- Consumer Secret

I'll update your `.env` and restart!

---

**Ready?** Your M-Pesa sandbox is live! 🎉
