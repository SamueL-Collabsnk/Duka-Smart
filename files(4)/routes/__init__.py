"""Routes package - thin wrappers so the original top-level modules can be used
by the application without moving files.

This keeps the repository layout unchanged while satisfying imports like
`from routes.products import products_bp` in `app.py`.
"""

__all__ = [
    "products",
    "sales",
    "stock",
    "payments",
    "ai_chat",
    "auth",
]
