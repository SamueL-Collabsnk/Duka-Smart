from models import Product, User
from database import db


def seed_data():
    if Product.query.count() > 0:
        return

    products = [
        Product(name="Brazilian Hair Weave 18\"", category="Hair Extensions", unit_price=3500, cost_price=2200, quantity=12, reorder_level=3),
        Product(name="Brazilian Hair Weave 20\"", category="Hair Extensions", unit_price=4200, cost_price=2800, quantity=8, reorder_level=3),
        Product(name="Peruvian Straight Bundle", category="Hair Extensions", unit_price=3800, cost_price=2400, quantity=5, reorder_level=3),
        Product(name="Olive Oil Conditioner 500ml", category="Hair Care", unit_price=450, cost_price=280, quantity=24, reorder_level=8),
        Product(name="Cantu Shea Butter Cream", category="Hair Care", unit_price=680, cost_price=420, quantity=18, reorder_level=6),
        Product(name="Edge Control Gel", category="Styling", unit_price=350, cost_price=200, quantity=3, reorder_level=5),
        Product(name="Black Bobby Pins (pack)", category="Accessories", unit_price=80, cost_price=40, quantity=2, reorder_level=10),
        Product(name="Lace Front Wig 14\"", category="Wigs", unit_price=8500, cost_price=5500, quantity=6, reorder_level=2),
        Product(name="Afro Kinky Bulk Hair", category="Hair Extensions", unit_price=1200, cost_price=750, quantity=15, reorder_level=4),
        Product(name="Hot Comb Electric", category="Tools", unit_price=1800, cost_price=1100, quantity=7, reorder_level=2),
        Product(name="Flat Iron Ceramic", category="Tools", unit_price=2200, cost_price=1400, quantity=4, reorder_level=2),
        Product(name="Scalp Oil Treatment", category="Hair Care", unit_price=320, cost_price=180, quantity=30, reorder_level=10),
        Product(name="Braiding Hair 1B", category="Braiding", unit_price=180, cost_price=100, quantity=45, reorder_level=15),
        Product(name="Braiding Hair 30", category="Braiding", unit_price=180, cost_price=100, quantity=38, reorder_level=15),
        Product(name="Blow Dryer Diffuser", category="Tools", unit_price=2800, cost_price=1800, quantity=3, reorder_level=2),
        Product(name="Hair Serum 100ml", category="Hair Care", unit_price=520, cost_price=310, quantity=20, reorder_level=6),
        Product(name="Satin Bonnet", category="Accessories", unit_price=250, cost_price=140, quantity=22, reorder_level=8),
        Product(name="Wide Tooth Comb", category="Accessories", unit_price=120, cost_price=60, quantity=16, reorder_level=8),
    ]

    db.session.add_all(products)

    if User.query.count() == 0:
        user = User(
            name="Grace Wanjiku",
            phone="0712345678",
            email="grace@dukasmart.com",
            business_name="Grace Beauty Palace",
            business_type="salon",
            is_verified=True
        )
        # Set a default password
        user.set_password("demo123456")
        db.session.add(user)

    db.session.commit()
    print("✅ Seed data loaded.")

