from flask import Blueprint, jsonify, request

expenses_bp = Blueprint("expenses", __name__)


@expenses_bp.route("/summary", methods=["GET"])
def expenses_summary():
    """Return a placeholder expenses summary (not implemented in core DB yet)."""
    days = int(request.args.get("days", 7))
    return jsonify({
        "total_expenses": 0,
        "categories": {},
        "daily": []
    })

__all__ = ["expenses_bp"]
