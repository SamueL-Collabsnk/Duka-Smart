from flask import Blueprint, jsonify, request
from models import Product, Sale
from database import db
from datetime import datetime, timedelta
from sqlalchemy import func
import os

ai_bp = Blueprint("ai", __name__)

# Lightweight, dependency-free AI response generator
# (replaces Anthropic client to avoid httpx/anthropic compatibility issues)


def get_business_context():
    """Pull live data from DB to give business assistant accurate context."""
    since = datetime.utcnow() - timedelta(days=7)
    sales = Sale.query.filter(Sale.created_at >= since).all()
    products = Product.query.all()

    top = (
        db.session.query(Sale.product_name, func.sum(Sale.quantity_sold).label("qty"), func.sum(Sale.total_amount).label("rev"))
        .filter(Sale.created_at >= since)
        .group_by(Sale.product_name)
        .order_by(func.sum(Sale.total_amount).desc())
        .limit(5)
        .all()
    )

    low_stock = [p for p in products if p.quantity <= p.reorder_level]
    total_rev = sum(s.total_amount for s in sales)

    return {
        "total_revenue": total_rev,
        "total_transactions": len(sales),
        "products_count": len(products),
        "top_products": top,
        "low_stock": low_stock,
        "all_products": products,
        "recent_sales": sales,
    }


def generate_ai_response(user_message, context):
    """Generate a helpful response based on user message and business context.
    
    This is a lightweight, dependency-free implementation that provides
    intelligent responses without requiring external API calls or client libraries.
    """
    msg_lower = user_message.lower()
    
    # Extract context
    total_rev = context["total_revenue"]
    tx_count = context["total_transactions"]
    top = context["top_products"]
    low = context["low_stock"]
    products = context["all_products"]
    
    # Sales/revenue questions
    if any(word in msg_lower for word in ["revenue", "sales", "earned", "made", "income"]):
        return f"Habari! Grace Beauty Palace has earned **KSh {total_rev:,.0f}** in the last 7 days from {tx_count} transactions. Your top performers are:\n" + \
               "\n".join(f"  • {r[0]}: {r[1]} units sold (KSh {r[2]:,.0f})" for r in top) + \
               "\n\nWant to boost these further? Focus on bundling and cross-selling! 💪"
    
    # Stock/reorder questions
    if any(word in msg_lower for word in ["stock", "inventory", "reorder", "low", "running out"]):
        if low:
            return f"⚠️ You have {len(low)} items running low:\n" + \
                   "\n".join(f"  • {p.name}: {p.quantity} units (reorder level: {p.reorder_level})" for p in low) + \
                   "\n\nPrioritize restocking the high-margin items first!"
        else:
            return "✅ Great news! All your stock levels are healthy. No urgent restocking needed."
    
    # Product performance
    if any(word in msg_lower for word in ["best seller", "top product", "popular", "performing"]):
        if top:
            return f"🌟 Your **top 5 performers** last week:\n" + \
                   "\n".join(f"  {i+1}. {r[0]}: {r[1]} units, KSh {r[2]:,.0f}" for i, r in enumerate(top)) + \
                   "\n\nThese are your gold mines—keep them well-stocked!"
        else:
            return "No sales data yet for the period. Start recording sales to see performance insights!"
    
    # M-Pesa/payment questions
    if any(word in msg_lower for word in ["mpesa", "payment", "khola", "pesa"]):
        return "💳 Duka Smart supports **M-Pesa** and **Cash** payments seamlessly. When a customer pays via M-Pesa, the system automatically generates a reference and tracks it. Both payment methods are recorded in your reports. Karibu sana! 🙌"
    
    # Pricing suggestions
    if any(word in msg_lower for word in ["price", "margin", "profit", "cost"]):
        avg_margin = sum((p.unit_price - p.cost_price) for p in products) / len(products) if products else 0
        return f"💰 Your average profit margin per product: **KSh {avg_margin:.0f}**. Focus on:\n" + \
               "  • Bundle slow-movers with fast movers\n" + \
               "  • Premium products (wigs, extensions) have higher margins\n" + \
               "  • Review pricing on accessories—they can boost margin % 📊"
    
    # General advice
    if any(word in msg_lower for word in ["help", "advice", "tips", "suggest", "how"]):
        return "📈 **Quick Growth Tips:**\n" + \
               "  • Track daily sales trends (Duka Smart does this for you!)\n" + \
               "  • Restock before running out (use low-stock alerts)\n" + \
               "  • Upsell: Bundle hair care with extensions\n" + \
               "  • M-Pesa speeds up payments—encourage it!\n" + \
               "Karibu! How else can I help? 😊"
    
    # Fallback helpful message
    return f"Habari! 👋 I'm your Duka Smart business assistant. Ask me about:\n" + \
           f"  • **Revenue & sales** trends\n" + \
           f"  • **Stock levels** and restocking\n" + \
           f"  • **Top products** and performance\n" + \
           f"  • **M-Pesa payments** and payment tracking\n" + \
           f"  • **Pricing & profit margins**\n" + \
           f"  • **Business tips**\n" + \
           f"\nRight now: KSh {total_rev:,.0f} revenue, {tx_count} transactions, {len(low)} items low on stock. What would you like to know?"


@ai_bp.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "")
    history = data.get("history", [])

    if not user_message:
        return jsonify({"error": "Message required"}), 400

    context = get_business_context()
    reply = generate_ai_response(user_message, context)

    return jsonify({"reply": reply, "success": True})
