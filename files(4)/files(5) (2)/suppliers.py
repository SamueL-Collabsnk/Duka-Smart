from flask import Blueprint, jsonify, request
from models import Supplier
from database import db

suppliers_bp = Blueprint("suppliers", __name__)


@suppliers_bp.route("/", methods=["GET"])
def get_suppliers():
    return jsonify([s.to_dict() for s in Supplier.query.order_by(Supplier.name).all()])


@suppliers_bp.route("/", methods=["POST"])
def add_supplier():
    d = request.json
    s = Supplier(
        name=d["name"],
        phone=d.get("phone", ""),
        whatsapp=d.get("whatsapp", d.get("phone", "")),
        supplies=d.get("supplies", ""),
        notes=d.get("notes", ""),
    )
    db.session.add(s)
    db.session.commit()
    return jsonify(s.to_dict()), 201


@suppliers_bp.route("/<int:sid>", methods=["PUT"])
def update_supplier(sid):
    s = Supplier.query.get_or_404(sid)
    d = request.json
    for f in ["name", "phone", "whatsapp", "supplies", "notes"]:
        if f in d:
            setattr(s, f, d[f])
    db.session.commit()
    return jsonify(s.to_dict())


@suppliers_bp.route("/<int:sid>", methods=["DELETE"])
def delete_supplier(sid):
    s = Supplier.query.get_or_404(sid)
    db.session.delete(s)
    db.session.commit()
    return jsonify({"message": "Deleted"})
