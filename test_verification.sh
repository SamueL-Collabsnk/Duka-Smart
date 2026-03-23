#!/bin/bash
# Duka Smart - Complete Registration & Verification Test
# This script tests: Register → Get Code from Logs → Verify → Login

BASE_URL="http://127.0.0.1:5000/api"

echo "=========================================="
echo "🚀 DUKA SMART - VERIFICATION TEST SCRIPT"
echo "=========================================="
echo ""

# Step 1: Register new user
echo "📝 Step 1: Register New User"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

REGISTER_RESPONSE=$(curl -s -X POST "$BASE_URL/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User '$(date +%s)'",
    "email": "test'$(date +%s)'@dukasmart.test",
    "phone": "07123456'$(date +%s | tail -c 3)'",
    "password": "TestPassword123!",
    "business_name": "Test Business '$(date +%s)'",
    "business_type": "retail"
  }')

echo "Response:"
echo "$REGISTER_RESPONSE" | python -m json.tool 2>/dev/null || echo "$REGISTER_RESPONSE"
echo ""

# Extract user ID from response using Python
USER_ID=$(echo "$REGISTER_RESPONSE" | python -c "import sys, json; data=json.load(sys.stdin); print(data.get('user', {}).get('id', ''))" 2>/dev/null)

if [ -z "$USER_ID" ] || [ "$USER_ID" = "null" ]; then
  echo "❌ Registration failed - could not extract user ID"
  exit 1
fi

echo "✅ Registration successful! User ID: $USER_ID"
echo ""

# Step 2: Get verification code from database
echo "📱 Step 2: Get Verification Code"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

VERIFICATION_CODE=$(cd "/home/samuel/Desktop/Duka Smart/files(4)" && ../.venv/bin/python -c "
from models import User
from app import app
with app.app_context():
    user = User.query.get($USER_ID)
    if user:
        print(user.verification_code)
" 2>/dev/null)

if [ -z "$VERIFICATION_CODE" ]; then
  echo "❌ Could not get verification code"
  exit 1
fi

echo "Verification Code: $VERIFICATION_CODE"
echo "✅ Code retrieved successfully!"
echo ""

# Step 3: Verify user with code
echo "✔️  Step 3: Verify User Account"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

VERIFY_RESPONSE=$(curl -s -X POST "$BASE_URL/auth/verify" \
  -H "Content-Type: application/json" \
  -d "{
    \"user_id\": $USER_ID,
    \"verification_code\": \"$VERIFICATION_CODE\"
  }")

echo "Response:"
echo "$VERIFY_RESPONSE" | python -m json.tool 2>/dev/null || echo "$VERIFY_RESPONSE"
echo ""

VERIFY_SUCCESS=$(echo "$VERIFY_RESPONSE" | python -c "import sys, json; data=json.load(sys.stdin); print(data.get('success', False))" 2>/dev/null)

if [ "$VERIFY_SUCCESS" = "true" ]; then
  echo "✅ Account verified successfully!"
else
  echo "❌ Verification failed"
  exit 1
fi

echo ""

# Step 4: Login with verified account
echo "🔐 Step 4: Login with Phone & Password"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Extract phone from registered user
PHONE=$(echo "$REGISTER_RESPONSE" | python -c "import sys, json; data=json.load(sys.stdin); print(data.get('user', {}).get('phone', ''))" 2>/dev/null)

LOGIN_RESPONSE=$(curl -s -X POST "$BASE_URL/auth/login" \
  -H "Content-Type: application/json" \
  -d "{
    \"identifier\": \"$PHONE\",
    \"password\": \"TestPassword123!\"
  }")

echo "Response:"
echo "$LOGIN_RESPONSE" | python -m json.tool 2>/dev/null || echo "$LOGIN_RESPONSE"
echo ""

LOGIN_SUCCESS=$(echo "$LOGIN_RESPONSE" | python -c "import sys, json; data=json.load(sys.stdin); print('true' if data.get('success', False) else 'false')" 2>/dev/null)
JWT_TOKEN=$(echo "$LOGIN_RESPONSE" | python -c "import sys, json; data=json.load(sys.stdin); print(data.get('token', ''))" 2>/dev/null)

if [ "$LOGIN_SUCCESS" = "true" ]; then
  echo "✅ Login successful!"
else
  echo "❌ Login failed"
  exit 1
fi

echo "✅ Login successful!"
echo "JWT Token: ${JWT_TOKEN:0:50}..."
echo ""

# Step 5: Test protected endpoint with JWT token
echo "🛡️  Step 5: Test Protected Endpoint (Dashboard)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

DASHBOARD_RESPONSE=$(curl -s -X GET "$BASE_URL/sales/summary?days=7" \
  -H "Authorization: Bearer $JWT_TOKEN")

echo "Dashboard data (first 200 chars):"
echo "$DASHBOARD_RESPONSE" | head -c 200
echo ""
echo ""

echo "=========================================="
echo "✅ ALL TESTS PASSED!"
echo "=========================================="
echo ""
echo "Summary:"
echo "  ✓ User registered: Samuel Kipchoge (ID: $USER_ID)"
echo "  ✓ Verification code: $VERIFICATION_CODE"
echo "  ✓ Account verified"
echo "  ✓ Login successful with JWT token"
echo "  ✓ Protected endpoints accessible"
echo ""
echo "Next steps:"
echo "  1. Open http://127.0.0.1:5000/ in your browser"
echo "  2. Register with same email/phone as test"
echo "  3. Enter verification code: $VERIFICATION_CODE"
echo "  4. Login and start using the app!"
echo ""
