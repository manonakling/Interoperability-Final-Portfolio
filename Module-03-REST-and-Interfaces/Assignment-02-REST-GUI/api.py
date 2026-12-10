
from flask import Flask, request, jsonify
import math

app = Flask(__name__)


@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data."}), 400

    # Validate required purchase fields
    for field in ("product_id", "description", "name"):
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            return jsonify({
                "error": f"{field} cannot be empty."
            }), 400

    # Validate customer email
    email = data.get("email")
    if not isinstance(email, str) or "@" not in email:
        return jsonify({
            "error": "Enter a valid email address."
        }), 400

    # Validate purchase price
    try:
        price = float(data.get("price"))
    except (TypeError, ValueError):
        return jsonify({
            "error": "Enter a valid numerical price."
        }), 400

    if not math.isfinite(price) or not 0 <= price <= 1000:
        return jsonify({
            "error": "Price must be between $0.00 and $1,000.00."
        }), 400

    # Validate purchase location
    if not isinstance(data.get("online"), bool):
        return jsonify({
            "error": "Online must be true or false."
        }), 400

    print("Received purchase:", data)

    return jsonify({
        "status": "ok",
        "message": "Purchase received successfully!",
        "received": data
    }), 200


if __name__ == "__main__":
    app.run(port=5000, debug=True)
