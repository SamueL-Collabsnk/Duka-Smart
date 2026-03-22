from flask import Blueprint, jsonify, request
from models import Payment, Sale
from database import db
import uuid
import random
import string

payments_bp = Blueprint("payments", __name__)


def generate_mpesa_ref():
    """Generate a realistic M-Pesa reference code."""
    return "MP" + "".join(random.choices(string.ascii_uppercase + string.digits, k=8))


@payments_bp.route("/mpesa/stk", methods=["POST"])
def mpesa_stk_push():
    """
    Simulate M-Pesa STK Push.
    In production: integrate with Safaricom Daraja API.
    Endpoint: https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest
    """
    data = request.json
    phone = data.get("phone", "").replace("+", "").replace(" ", "")
    amount = data.get("amount")
    sale_id = data.get("sale_id")

    if not phone or not amount:
        return jsonify({"error": "Phone and amount required"}), 400

    # Normalize Kenyan phone to 254 format
    if phone.startswith("0"):
        phone = "254" + phone[1:]

    mpesa_ref = generate_mpesa_ref()

    payment = Payment(
        sale_id=sale_id,
        amount=amount,
        method="mpesa",
        mpesa_ref=mpesa_ref,
        phone=phone,
        status="completed",  # In production: "pending" until callback
    )
    db.session.add(payment)

    if sale_id:
        sale = Sale.query.get(sale_id)
        if sale:
            sale.mpesa_ref = mpesa_ref

    db.session.commit()

    return jsonify({
        "success": True,
        "mpesa_ref": mpesa_ref,
        "message": f"Payment of KSh {amount:,} received from {phone}",
        "payment": payment.to_dict(),
    })


@payments_bp.route("/cash", methods=["POST"])
def record_cash():
    data = request.json
    payment = Payment(
        sale_id=data.get("sale_id"),
        amount=data["amount"],
        method="cash",
        status="completed",
    )
    db.session.add(payment)
    db.session.commit()
    return jsonify({"success": True, "payment": payment.to_dict()})


@payments_bp.route("/", methods=["GET"])
def get_payments():
    payments = Payment.query.order_by(Payment.created_at.desc()).limit(50).all()
    return jsonify([p.to_dict() for p in payments])


@payments_bp.route("/mpesa/callback", methods=["POST"])
def mpesa_callback():
    """
    Daraja API callback handler.
    Safaricom posts payment confirmation here.
    Register this URL in your Daraja app settings.
    """
    data = request.json
    result_code = data.get("Body", {}).get("stkCallback", {}).get("ResultCode")
    metadata = data.get("Body", {}).get("stkCallback", {}).get("CallbackMetadata", {})

    if result_code == 0:
        items = {i["Name"]: i.get("Value") for i in metadata.get("Item", [])}
        mpesa_ref = items.get("MpesaReceiptNumber")
        phone = str(items.get("PhoneNumber", ""))
        amount = items.get("Amount")

        payment = Payment.query.filter_by(mpesa_ref=mpesa_ref).first()
        if payment:
            payment.status = "completed"
            db.session.commit()

    return jsonify({"ResultCode": 0, "ResultDesc": "Accepted"})
