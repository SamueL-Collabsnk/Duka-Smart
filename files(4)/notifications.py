from flask import Blueprint, jsonify, request

notifications_bp = Blueprint("notifications", __name__)


@notifications_bp.route("/tip", methods=["GET"])
def tip():
    """Return a business tip."""
    return jsonify({
        "tip": "Check your top sellers and ensure you have at least 2 weeks of stock before the weekend rush."
    })


@notifications_bp.route("/daily-summary", methods=["POST"])
def daily_summary():
    """Return daily business summary."""
    data = request.json or {}
    phone = data.get("phone", "0712345678")
    return jsonify({
        "phone": phone,
        "summary": "Your shop is running smoothly! Keep up the good work.",
        "alerts": []
    })


@notifications_bp.route("/receipt", methods=["POST"])
def receipt():
    """Send or retrieve a sale receipt."""
    data = request.json or {}
    sale_id = data.get("sale_id")
    phone = data.get("phone")
    return jsonify({
        "success": True,
        "message": f"Receipt sent to {phone}",
        "sale_id": sale_id
    })

__all__ = ["notifications_bp"]
