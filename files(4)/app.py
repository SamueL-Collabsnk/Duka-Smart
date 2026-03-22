from flask import Flask, send_file
from flask_cors import CORS
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

from database import db
from routes.products import products_bp
from routes.sales import sales_bp
from routes.stock import stock_bp
from routes.payments import payments_bp
from routes.ai_chat import ai_bp
from routes.auth import auth_bp
from routes.expenses import expenses_bp
from routes.notifications import notifications_bp
from routes.suppliers import suppliers_bp

app = Flask(__name__, static_folder=".", static_url_path="")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///duka.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "duka-smart-secret-2024")

CORS(app, origins=["*"])
db.init_app(app)

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(products_bp, url_prefix="/api/products")
app.register_blueprint(sales_bp, url_prefix="/api/sales")
app.register_blueprint(stock_bp, url_prefix="/api/stock")
app.register_blueprint(payments_bp, url_prefix="/api/payments")
app.register_blueprint(ai_bp, url_prefix="/api/ai")
app.register_blueprint(expenses_bp, url_prefix="/api/expenses")
app.register_blueprint(notifications_bp, url_prefix="/api/notifications")
app.register_blueprint(suppliers_bp, url_prefix="/api/suppliers")


@app.route("/")
def login():
    """Serve the login page as the entry point."""
    return send_file("login.html")


@app.route("/dashboard")
def dashboard():
    """Serve the main dashboard/app page after login."""
    return send_file("files(5) (2)/index.html")


with app.app_context():
    db.create_all()
    from seed import seed_data
    seed_data()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
