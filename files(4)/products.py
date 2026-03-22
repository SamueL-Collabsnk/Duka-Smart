from flask import Blueprint, jsonify, request
from models import Product
from database import db

products_bp = Blueprint("products", __name__)


@products_bp.route("/", methods=["GET"])
def get_products():
    category = request.args.get("category")
    low_stock = request.args.get("low_stock")
    query = Product.query
    if category:
        query = query.filter_by(category=category)
    if low_stock == "true":
        products = [p for p in query.all() if p.quantity <= p.reorder_level]
        return jsonify([p.to_dict() for p in products])
    return jsonify([p.to_dict() for p in query.order_by(Product.name).all()])


@products_bp.route("/<int:pid>", methods=["GET"])
def get_product(pid):
    p = Product.query.get_or_404(pid)
    return jsonify(p.to_dict())


@products_bp.route("/", methods=["POST"])
def add_product():
    data = request.json
    p = Product(
        name=data["name"],
        category=data.get("category", "General"),
        unit_price=data["unit_price"],
        cost_price=data.get("cost_price", 0),
        quantity=data.get("quantity", 0),
        reorder_level=data.get("reorder_level", 5),
        unit=data.get("unit", "piece"),
    )
    db.session.add(p)
    db.session.commit()
    return jsonify(p.to_dict()), 201


@products_bp.route("/<int:pid>", methods=["PUT"])
def update_product(pid):
    p = Product.query.get_or_404(pid)
    data = request.json
    for field in ["name", "category", "unit_price", "cost_price", "quantity", "reorder_level", "unit"]:
        if field in data:
            setattr(p, field, data[field])
    db.session.commit()
    return jsonify(p.to_dict())


@products_bp.route("/<int:pid>", methods=["DELETE"])
def delete_product(pid):
    p = Product.query.get_or_404(pid)
    db.session.delete(p)
    db.session.commit()
    return jsonify({"message": "Deleted"})


@products_bp.route("/categories", methods=["GET"])
def get_categories():
    cats = db.session.query(Product.category).distinct().all()
    return jsonify([c[0] for c in cats if c[0]])
