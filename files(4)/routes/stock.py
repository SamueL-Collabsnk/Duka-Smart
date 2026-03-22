from flask import Blueprint, jsonify, request
from models import Product
from database import db

stock_bp = Blueprint("stock", __name__)


@stock_bp.route("/low", methods=["GET"])
def low_stock():
    """Return products at or below reorder level."""
    products = Product.query.all()
    low = [p.to_dict() for p in products if p.quantity <= p.reorder_level]
    return jsonify(low)


@stock_bp.route("/adjust", methods=["POST"])
def adjust_stock():
    data = request.json
    pid = data.get("product_id")
    delta = int(data.get("delta", 0))
    p = Product.query.get_or_404(pid)
    p.quantity = max(0, p.quantity + delta)
    db.session.commit()
    return jsonify(p.to_dict())


@stock_bp.route("/restock", methods=["POST"])
def restock():
    """Add units to product stock."""
    data = request.json
    pid = data.get("product_id")
    qty = int(data.get("quantity", 0))
    if qty < 1:
        return jsonify({"error": "Quantity must be > 0"}), 400
    p = Product.query.get_or_404(pid)
    p.quantity += qty
    db.session.commit()
    return jsonify(p.to_dict())

__all__ = ["stock_bp"]
