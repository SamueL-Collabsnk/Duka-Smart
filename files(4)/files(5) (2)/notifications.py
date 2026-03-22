from flask import Blueprint, jsonify, request
from models import Sale, Product, Expense
from database import db
from datetime import datetime, timedelta
from sqlalchemy import func
import anthropic
import os

notifications_bp = Blueprint("notifications", __name__)

# Africa's Talking integration
# pip install africastalking
# In production: set AT_USERNAME and AT_API_KEY env vars
AT_USERNAME = os.environ.get("AT_USERNAME", "sandbox")
AT_API_KEY = os.environ.get("AT_API_KEY", "")


def get_at_sms():
    """Get Africa's Talking SMS service. Returns None if not configured."""
    try:
        import africastalking
        africastalking.initialize(AT_USERNAME, AT_API_KEY)
        return africastalking.SMS
    except Exception:
        return None


def send_sms_simulation(phone, message):
    """Simulate SMS sending when AT is not configured."""
    print(f"[SMS SIMULATION] To: {phone}")
    print(f"[SMS SIMULATION] Message: {message}")
    return {"success": True, "simulated": True, "phone": phone, "message": message}


@notifications_bp.route("/receipt", methods=["POST"])
def send_receipt():
    """Send sale receipt via SMS to customer."""
    d = request.json
    sale_id = d.get("sale_id")
    phone = d.get("phone", "").strip()

    if not phone:
        return jsonify({"error": "Customer phone required"}), 400

    sale = Sale.query.get(sale_id) if sale_id else None
    if not sale:
        return jsonify({"error": "Sale not found"}), 404

    if phone.startswith("0"):
        phone_e164 = "+254" + phone[1:]
    elif phone.startswith("254"):
        phone_e164 = "+" + phone
    else:
        phone_e164 = phone

    biz = "Grace Beauty Palace"
    msg = (
        f"Receipt from {biz}\n"
        f"Item: {sale.product_name}\n"
        f"Qty: {sale.quantity_sold}\n"
        f"Amount: KSh {sale.total_amount:,.0f}\n"
        f"Payment: {sale.payment_method.upper()}"
        + (f"\nRef: {sale.mpesa_ref}" if sale.mpesa_ref else "")
        + f"\nDate: {sale.created_at.strftime('%d %b %Y %H:%M')}\n"
        f"Thank you for shopping with us!"
    )

    sms = get_at_sms()
    if sms and AT_API_KEY:
        try:
            response = sms.send(msg, [phone_e164])
            return jsonify({"success": True, "response": response, "message": msg})
        except Exception as e:
            return jsonify({"success": False, "error": str(e), "simulated_msg": msg})
    else:
        result = send_sms_simulation(phone_e164, msg)
        return jsonify({**result, "preview": msg,
                        "note": "Set AT_USERNAME + AT_API_KEY env vars for real SMS delivery."})


@notifications_bp.route("/daily-summary", methods=["POST"])
def send_daily_summary():
    """Generate and send daily business summary via SMS."""
    d = request.json or {}
    owner_phone = d.get("phone", "0712345678")

    today = datetime.utcnow().date()
    since = datetime.combine(today, datetime.min.time())
    sales = Sale.query.filter(Sale.created_at >= since).all()
    revenue = sum(s.total_amount for s in sales)
    txns = len(sales)

    products = Product.query.all()
    low_stock = [p for p in products if p.quantity <= p.reorder_level]

    top = (
        db.session.query(Sale.product_name, func.sum(Sale.total_amount).label("rev"))
        .filter(Sale.created_at >= since)
        .group_by(Sale.product_name)
        .order_by(func.sum(Sale.total_amount).desc())
        .first()
    )

    msg = (
        f"Duka Smart Daily Summary\n"
        f"Date: {today.strftime('%d %b %Y')}\n"
        f"Revenue: KSh {revenue:,.0f}\n"
        f"Transactions: {txns}\n"
    )
    if top:
        msg += f"Top seller: {top[0]}\n"
    if low_stock:
        names = ", ".join(p.name for p in low_stock[:3])
        msg += f"Low stock ({len(low_stock)}): {names}\n"
    msg += "Have a great day!"

    if owner_phone.startswith("0"):
        phone_e164 = "+254" + owner_phone[1:]
    else:
        phone_e164 = owner_phone

    sms = get_at_sms()
    if sms and AT_API_KEY:
        try:
            response = sms.send(msg, [phone_e164])
            return jsonify({"success": True, "response": response, "message": msg})
        except Exception as e:
            return jsonify({"success": False, "error": str(e), "preview": msg})
    else:
        return jsonify({
            "success": True, "simulated": True, "preview": msg,
            "note": "Set AT_USERNAME + AT_API_KEY env vars for real SMS."
        })


@notifications_bp.route("/tip", methods=["GET"])
def business_tip():
    """Generate a daily AI business tip based on current data."""
    since = datetime.utcnow() - timedelta(days=7)
    sales = Sale.query.filter(Sale.created_at >= since).all()
    products = Product.query.all()
    low_stock = [p for p in products if p.quantity <= p.reorder_level]

    top = (
        db.session.query(Sale.product_name, func.sum(Sale.quantity_sold).label("qty"))
        .filter(Sale.created_at >= since)
        .group_by(Sale.product_name)
        .order_by(func.sum(Sale.quantity_sold).desc())
        .limit(3)
        .all()
    )

    revenue = sum(s.total_amount for s in sales)
    context = (
        f"You are a practical business advisor for a Nairobi hair salon called Grace Beauty Palace. "
        f"Give ONE specific, actionable tip in 2-3 sentences max. Be direct and friendly. "
        f"Base it on this data — 7-day revenue: KSh {revenue:,.0f}, "
        f"top sellers: {', '.join(r[0] for r in top)}, "
        f"low stock items: {', '.join(p.name for p in low_stock[:3]) or 'none'}. "
        f"The tip should be immediately actionable today. No intro phrases like 'Great news' or 'As a business owner'."
    )

    try:
        client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", ""))
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=120,
            messages=[{"role": "user", "content": context}],
        )
        tip = response.content[0].text.strip()
    except Exception:
        tip = "Check your top 3 sellers from last week and make sure you have at least 2 weeks of stock for each — running out of your best product is the easiest way to lose revenue."

    return jsonify({"tip": tip})
