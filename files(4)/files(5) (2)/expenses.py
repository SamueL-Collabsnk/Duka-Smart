from flask import Blueprint, jsonify, request
from models import Expense
from database import db
from datetime import datetime, timedelta
from sqlalchemy import func

expenses_bp = Blueprint("expenses", __name__)

CATEGORIES = ["Rent", "Electricity", "Water", "Salaries", "Stock Purchase",
              "Transport", "Marketing", "Equipment", "Packaging", "Other"]


@expenses_bp.route("/", methods=["GET"])
def get_expenses():
    days = int(request.args.get("days", 30))
    since = datetime.utcnow() - timedelta(days=days)
    expenses = Expense.query.filter(Expense.created_at >= since).order_by(Expense.created_at.desc()).all()
    return jsonify([e.to_dict() for e in expenses])


@expenses_bp.route("/", methods=["POST"])
def add_expense():
    d = request.json
    e = Expense(
        description=d["description"],
        category=d.get("category", "Other"),
        amount=float(d["amount"]),
        paid_via=d.get("paid_via", "cash"),
        receipt_ref=d.get("receipt_ref", ""),
    )
    db.session.add(e)
    db.session.commit()
    return jsonify(e.to_dict()), 201


@expenses_bp.route("/<int:eid>", methods=["DELETE"])
def delete_expense(eid):
    e = Expense.query.get_or_404(eid)
    db.session.delete(e)
    db.session.commit()
    return jsonify({"message": "Deleted"})


@expenses_bp.route("/summary", methods=["GET"])
def expense_summary():
    days = int(request.args.get("days", 30))
    since = datetime.utcnow() - timedelta(days=days)
    rows = (
        db.session.query(Expense.category, func.sum(Expense.amount).label("total"))
        .filter(Expense.created_at >= since)
        .group_by(Expense.category)
        .order_by(func.sum(Expense.amount).desc())
        .all()
    )
    total = sum(r[1] for r in rows)
    return jsonify({
        "total": round(total, 2),
        "by_category": [{"category": r[0], "total": round(r[1], 2)} for r in rows],
    })


@expenses_bp.route("/categories", methods=["GET"])
def get_categories():
    return jsonify(CATEGORIES)
