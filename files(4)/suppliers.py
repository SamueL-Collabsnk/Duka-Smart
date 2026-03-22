from flask import Blueprint, jsonify, request
from database import db

suppliers_bp = Blueprint("suppliers", __name__)


class Supplier(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    phone = db.Column(db.String(20))
    whatsapp = db.Column(db.String(20))
    supplies = db.Column(db.String(300))
    notes = db.Column(db.Text)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "phone": self.phone,
            "whatsapp": self.whatsapp,
            "supplies": self.supplies,
            "notes": self.notes,
        }


@suppliers_bp.route("/", methods=["GET"])
def get_suppliers():
    """Get all suppliers."""
    suppliers = Supplier.query.all()
    return jsonify([s.to_dict() for s in suppliers])


@suppliers_bp.route("/", methods=["POST"])
def add_supplier():
    """Add a new supplier."""
    data = request.json or {}
    supplier = Supplier(
        name=data.get("name"),
        phone=data.get("phone"),
        whatsapp=data.get("whatsapp") or data.get("phone"),
        supplies=data.get("supplies"),
        notes=data.get("notes"),
    )
    db.session.add(supplier)
    db.session.commit()
    return jsonify(supplier.to_dict()), 201


@suppliers_bp.route("/<int:sid>", methods=["GET"])
def get_supplier(sid):
    """Get a supplier by ID."""
    supplier = Supplier.query.get_or_404(sid)
    return jsonify(supplier.to_dict())


@suppliers_bp.route("/<int:sid>", methods=["PUT"])
def update_supplier(sid):
    """Update a supplier."""
    data = request.json or {}
    supplier = Supplier.query.get_or_404(sid)
    supplier.name = data.get("name", supplier.name)
    supplier.phone = data.get("phone", supplier.phone)
    supplier.whatsapp = data.get("whatsapp", supplier.whatsapp)
    supplier.supplies = data.get("supplies", supplier.supplies)
    supplier.notes = data.get("notes", supplier.notes)
    db.session.commit()
    return jsonify(supplier.to_dict())


@suppliers_bp.route("/<int:sid>", methods=["DELETE"])
def delete_supplier(sid):
    """Delete a supplier."""
    supplier = Supplier.query.get_or_404(sid)
    db.session.delete(supplier)
    db.session.commit()
    return jsonify({"message": "Deleted"})


__all__ = ["suppliers_bp", "Supplier"]
