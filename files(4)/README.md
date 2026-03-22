# Duka Smart — SME Operations Assistant

A full-stack business management dashboard for Nairobi SMEs (salons, hardware stores, boutiques).
Includes M-Pesa + cash payments, AI business assistant (Claude), inventory management, and sales analytics.

---

## Project Structure

```
duka-smart/
├── backend/
│   ├── app.py              # Flask app entry point
│   ├── database.py         # SQLAlchemy setup
│   ├── models.py           # DB models: User, Product, Sale, Payment
│   ├── seed.py             # Demo data (hair salon products)
│   ├── requirements.txt    # Python dependencies
│   └── routes/
│       ├── auth.py         # Login / profile
│       ├── products.py     # Product CRUD
│       ├── sales.py        # Record sales + summary analytics
│       ├── stock.py        # Restock endpoint
│       ├── payments.py     # M-Pesa STK Push + cash
│       └── ai_chat.py      # Claude AI assistant
└── frontend/
    └── index.html          # Full single-file frontend (no build step)
```

---

## Quick Start

### 1. Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set your Anthropic API key
export ANTHROPIC_API_KEY="sk-ant-..."

# Run the Flask server
python app.py
```

Backend runs at: http://localhost:5000

### 2. Frontend

Just open the file in your browser:
```bash
open frontend/index.html
# Or: double-click frontend/index.html
```

No build step needed. The frontend is a single HTML file.

---

## M-Pesa Integration

The app simulates M-Pesa STK Push out of the box.

### To go live with real M-Pesa (Safaricom Daraja API):

1. Register at https://developer.safaricom.co.ke
2. Create an app to get `Consumer Key` and `Consumer Secret`
3. In `routes/payments.py`, replace the simulation with:

```python
import requests, base64
from datetime import datetime

def get_access_token():
    credentials = base64.b64encode(f"{CONSUMER_KEY}:{CONSUMER_SECRET}".encode()).decode()
    r = requests.get(
        "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials",
        headers={"Authorization": f"Basic {credentials}"}
    )
    return r.json()["access_token"]

def stk_push(phone, amount, account_ref="DukaSmart"):
    token = get_access_token()
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    password = base64.b64encode(f"{SHORTCODE}{PASSKEY}{timestamp}".encode()).decode()
    payload = {
        "BusinessShortCode": SHORTCODE,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": int(amount),
        "PartyA": phone,
        "PartyB": SHORTCODE,
        "PhoneNumber": phone,
        "CallBackURL": "https://yourdomain.com/api/payments/mpesa/callback",
        "AccountReference": account_ref,
        "TransactionDesc": "Duka Smart Payment"
    }
    r = requests.post(
        "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest",
        json=payload,
        headers={"Authorization": f"Bearer {token}"}
    )
    return r.json()
```

4. Register your `/api/payments/mpesa/callback` URL in your Daraja app

---

## API Endpoints

| Method | Endpoint                  | Description                    |
|--------|---------------------------|--------------------------------|
| GET    | /api/products/            | List all products              |
| POST   | /api/products/            | Add a product                  |
| PUT    | /api/products/:id         | Update product                 |
| DELETE | /api/products/:id         | Delete product                 |
| POST   | /api/sales/               | Record a sale                  |
| GET    | /api/sales/summary        | Dashboard analytics            |
| GET    | /api/sales/?days=7        | Sales log                      |
| POST   | /api/stock/restock        | Add stock to a product         |
| POST   | /api/payments/mpesa/stk   | Trigger M-Pesa STK Push        |
| POST   | /api/payments/cash        | Record cash payment            |
| POST   | /api/payments/mpesa/callback | Daraja callback handler     |
| POST   | /api/ai/chat              | AI business assistant chat     |

---

## Environment Variables

```env
ANTHROPIC_API_KEY=sk-ant-...
```

---

## Tech Stack

- **Backend**: Python 3.11+, Flask, SQLAlchemy, SQLite
- **Frontend**: Vanilla HTML/CSS/JS, Chart.js
- **AI**: Claude (claude-haiku-4-5-20251001) via Anthropic SDK
- **Payments**: Safaricom Daraja API (M-Pesa STK Push)
- **Deploy**: Vercel (frontend) + Railway or Render (backend)

---

## Demo Credentials

The app auto-seeds with:
- Business: **Grace Beauty Palace** (hair salon)
- 18 products across categories: Hair Extensions, Hair Care, Styling, Tools, Accessories
- Login phone: **0712345678**

---

## Deployment (1-click)

### Backend on Railway
```bash
# Install Railway CLI
npm install -g @railway/cli
railway login
railway init
railway up
```

### Frontend on Vercel
```bash
# Update API base URL in index.html from localhost:5000 to your Railway URL
# Then deploy:
npx vercel frontend/
```
