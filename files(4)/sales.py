from flask import Blueprint, jsonify, request
from models import Sale, Product
from database import db
from datetime import datetime, timedelta
from sqlalchemy import func

sales_bp = Blueprint("sales", __name__)


@sales_bp.route("/", methods=["GET"])
def get_sales():
    days = int(request.args.get("days", 7))
    since = datetime.utcnow() - timedelta(days=days)
    sales = Sale.query.filter(Sale.created_at >= since).order_by(Sale.created_at.desc()).all()
    return jsonify([s.to_dict() for s in sales])


@sales_bp.route("/", methods=["POST"])
def record_sale():
    data = request.json
    product = Product.query.get_or_404(data["product_id"])

    qty = int(data["quantity_sold"])
    if product.quantity < qty:
        return jsonify({"error": f"Only {product.quantity} units in stock"}), 400

    sale = Sale(
        product_id=product.id,
        product_name=product.name,
        quantity_sold=qty,
        unit_price=data.get("unit_price", product.unit_price),
        total_amount=qty * data.get("unit_price", product.unit_price),
        payment_method=data.get("payment_method", "cash"),
        mpesa_ref=data.get("mpesa_ref"),
        customer_name=data.get("customer_name"),
        customer_phone=data.get("customer_phone"),
    )
    product.quantity -= qty
    db.session.add(sale)
    db.session.commit()
    return jsonify(sale.to_dict()), 201


@sales_bp.route("/summary", methods=["GET"])
def summary():
    days = int(request.args.get("days", 7))
    since = datetime.utcnow() - timedelta(days=days)
    sales = Sale.query.filter(Sale.created_at >= since).all()

    total_revenue = sum(s.total_amount for s in sales)
    total_transactions = len(sales)

    products = Product.query.all()
    total_cost = sum(
        s.quantity_sold * next((p.cost_price for p in products if p.id == s.product_id), 0)
        for s in sales
    )
    gross_profit = total_revenue - total_cost

    top_products = (
        db.session.query(Sale.product_name, func.sum(Sale.quantity_sold).label("qty"), func.sum(Sale.total_amount).label("rev"))
        .filter(Sale.created_at >= since)
        .group_by(Sale.product_name)
        .order_by(func.sum(Sale.total_amount).desc())
        .limit(5)
        .all()
    )

    daily = (
        db.session.query(func.date(Sale.created_at).label("day"), func.sum(Sale.total_amount).label("rev"))
        .filter(Sale.created_at >= since)
        .group_by(func.date(Sale.created_at))
        .order_by(func.date(Sale.created_at))
        .all()
    )

    payment_split = (
        db.session.query(Sale.payment_method, func.sum(Sale.total_amount).label("total"))
        .filter(Sale.created_at >= since)
        .group_by(Sale.payment_method)
        .all()
    )

    low_stock = [p.to_dict() for p in products if p.quantity <= p.reorder_level]

    return jsonify({
        "total_revenue": round(total_revenue, 2),
        "total_transactions": total_transactions,
        "gross_profit": round(gross_profit, 2),
        "top_products": [{"name": r[0], "qty": r[1], "revenue": round(r[2], 2)} for r in top_products],
        "daily_revenue": [{"date": str(r[0]), "revenue": round(r[1], 2)} for r in daily],
        "payment_split": [{"method": r[0], "total": round(r[1], 2)} for r in payment_split],
        "low_stock_count": len(low_stock),
        "low_stock_items": low_stock,
    })
