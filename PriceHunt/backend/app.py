# ============================================================
#   PriceHunt - Backend Server
#   FILE     : app.py
#   PURPOSE  : This is the BACKEND — it handles all the data
#              and sends it to the frontend when requested
#   RUN      : python app.py
#   REQUIRES : pip install flask flask-cors
# ============================================================

from flask import Flask, jsonify, request
from flask_cors import CORS
from data import PRODUCTS  # import our product database

# Create the Flask app
app = Flask(__name__)

# CORS allows our frontend (HTML) to talk to this backend
# Without this, browser will block the connection
CORS(app)


# ─────────────────────────────────────────────────────────
# ROUTE 1: GET /api/products
# PURPOSE : Return ALL products in the database
# URL     : http://localhost:5000/api/products
# ─────────────────────────────────────────────────────────
@app.route('/api/products', methods=['GET'])
def get_all_products():
    return jsonify({
        "success": True,
        "count": len(PRODUCTS),
        "products": PRODUCTS
    })


# ─────────────────────────────────────────────────────────
# ROUTE 2: GET /api/search?q=iphone
# PURPOSE : Search products by keyword
# URL     : http://localhost:5000/api/search?q=iphone
# ─────────────────────────────────────────────────────────
@app.route('/api/search', methods=['GET'])
def search_products():
    # Get the 'q' query parameter from the URL
    query = request.args.get('q', '').strip().lower()

    if not query:
        return jsonify({"success": False, "message": "Please provide a search query"}), 400

    results = []

    for product in PRODUCTS:
        # Check if query matches name, brand, category or keywords
        match = (
            query in product['name'].lower() or
            query in product['brand'].lower() or
            query in product['category'].lower() or
            any(query in kw or kw.startswith(query) for kw in product['keywords'])
        )
        if match:
            results.append(product)

    return jsonify({
        "success": True,
        "query": query,
        "count": len(results),
        "products": results
    })


# ─────────────────────────────────────────────────────────
# ROUTE 3: GET /api/suggestions?q=iph
# PURPOSE : Return live autocomplete suggestions (max 8)
# URL     : http://localhost:5000/api/suggestions?q=iph
# ─────────────────────────────────────────────────────────
@app.route('/api/suggestions', methods=['GET'])
def get_suggestions():
    query = request.args.get('q', '').strip().lower()

    if not query or len(query) < 1:
        return jsonify({"success": True, "suggestions": []})

    suggestions = []

    for product in PRODUCTS:
        match = (
            any(kw.startswith(query) or query in kw for kw in product['keywords']) or
            product['name'].lower().startswith(query) or
            query in product['name'].lower() or
            query in product['brand'].lower()
        )
        if match:
            # Get minimum available price
            prices = [v for v in product['stores'].values() if v]
            min_price = min(prices) if prices else None

            suggestions.append({
                "id": product['id'],
                "name": product['name'],
                "brand": product['brand'],
                "category": product['category'],
                "emoji": product['emoji'],
                "min_price": min_price
            })

        if len(suggestions) >= 8:
            break

    return jsonify({"success": True, "suggestions": suggestions})


# ─────────────────────────────────────────────────────────
# ROUTE 4: GET /api/product/<id>
# PURPOSE : Get one specific product by its ID
# URL     : http://localhost:5000/api/product/1
# ─────────────────────────────────────────────────────────
@app.route('/api/product/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)

    if not product:
        return jsonify({"success": False, "message": "Product not found"}), 404

    return jsonify({"success": True, "product": product})


# ─────────────────────────────────────────────────────────
# ROUTE 5: GET /api/compare/<id>
# PURPOSE : Get price comparison for a product
#           Returns sorted store prices + savings info
# URL     : http://localhost:5000/api/compare/1
# ─────────────────────────────────────────────────────────
@app.route('/api/compare/<int:product_id>', methods=['GET'])
def compare_prices(product_id):
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)

    if not product:
        return jsonify({"success": False, "message": "Product not found"}), 404

    # Build comparison list — only available stores
    comparison = []
    for store, price in product['stores'].items():
        delivery = product.get('delivery', {}).get(store, '')
        comparison.append({
            "store": store,
            "price": price,
            "available": price is not None,
            "delivery": delivery
        })

    # Sort: available first (by price), then unavailable
    available = [c for c in comparison if c['available']]
    unavailable = [c for c in comparison if not c['available']]
    available.sort(key=lambda x: x['price'])

    cheapest = available[0] if available else None
    most_expensive = available[-1] if available else None
    savings = (most_expensive['price'] - cheapest['price']) if (cheapest and most_expensive) else 0

    return jsonify({
        "success": True,
        "product_name": product['name'],
        "comparison": available + unavailable,
        "cheapest_store": cheapest['store'] if cheapest else None,
        "cheapest_price": cheapest['price'] if cheapest else None,
        "max_savings": savings
    })


# ─────────────────────────────────────────────────────────
# ROUTE 6: GET /api/categories
# PURPOSE : Get all unique categories
# ─────────────────────────────────────────────────────────
@app.route('/api/categories', methods=['GET'])
def get_categories():
    cats = list(set(p['category'] for p in PRODUCTS))
    return jsonify({"success": True, "categories": sorted(cats)})


# ─────────────────────────────────────────────────────────
# START THE SERVER
# ─────────────────────────────────────────────────────────
if __name__ == '__main__':
    print("=" * 45)
    print("  🚀 PriceHunt Backend Server Starting...")
    print("  📡 URL: http://localhost:5000")
    print("  🔍 Search: http://localhost:5000/api/search?q=iphone")
    print("=" * 45)
    app.run(debug=True, port=5000)
