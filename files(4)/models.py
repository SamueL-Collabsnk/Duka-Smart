from database import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=True)
    phone = db.Column(db.String(20), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    business_name = db.Column(db.String(150))
    business_type = db.Column(db.String(50))
    
    # Authentication & Security
    is_verified = db.Column(db.Boolean, default=False)
    verification_code = db.Column(db.String(10))  # 6-digit code for email/SMS verification
    verification_token = db.Column(db.String(100))
    verification_method = db.Column(db.String(20))  # 'email' or 'sms'
    verification_code_generated = db.Column(db.DateTime)  # When verification code was generated
    last_login = db.Column(db.DateTime)
    biometric_enabled = db.Column(db.Boolean, default=False)
    biometric_data = db.Column(db.String(255))  # Placeholder for biometric signature
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def set_password(self, password):
        """Hash and set the password."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verify password against hash."""
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "business_name": self.business_name,
            "business_type": self.business_type,
            "is_verified": self.is_verified,
            "biometric_enabled": self.biometric_enabled,
            "created_at": self.created_at.isoformat(),
        }


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(80))
    unit_price = db.Column(db.Float, nullable=False)
    cost_price = db.Column(db.Float, default=0)
    quantity = db.Column(db.Integer, default=0)
    reorder_level = db.Column(db.Integer, default=5)
    unit = db.Column(db.String(30), default="piece")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "unit_price": self.unit_price,
            "cost_price": self.cost_price,
            "quantity": self.quantity,
            "reorder_level": self.reorder_level,
            "unit": self.unit,
            "low_stock": self.quantity <= self.reorder_level,
        }


class Sale(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey("product.id"), nullable=False)
    product_name = db.Column(db.String(150))
    quantity_sold = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(30), default="cash")
    mpesa_ref = db.Column(db.String(50))
    customer_name = db.Column(db.String(100))
    customer_phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "product_id": self.product_id,
            "product_name": self.product_name,
            "quantity_sold": self.quantity_sold,
            "unit_price": self.unit_price,
            "total_amount": self.total_amount,
            "payment_method": self.payment_method,
            "mpesa_ref": self.mpesa_ref,
            "customer_name": self.customer_name,
            "customer_phone": self.customer_phone,
            "created_at": self.created_at.isoformat(),
        }


class Payment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sale_id = db.Column(db.Integer, db.ForeignKey("sale.id"))
    amount = db.Column(db.Float, nullable=False)
    method = db.Column(db.String(30))
    mpesa_ref = db.Column(db.String(50))
    phone = db.Column(db.String(20))
    status = db.Column(db.String(20), default="pending")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "sale_id": self.sale_id,
            "amount": self.amount,
            "method": self.method,
            "mpesa_ref": self.mpesa_ref,
            "phone": self.phone,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
        }
