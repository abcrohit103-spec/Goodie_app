from flask import Blueprint, request, jsonify
from utils.db import get_db_connection

distribution_bp = Blueprint("distribution", __name__, url_prefix="/distribute")

@distribution_bp.route("", methods=["POST"])
def distribute_goodie():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    # Check quantity
    cursor.execute(
        "SELECT quantity_available FROM goodies WHERE goodie_id=%s",
        (data["goodie_id"],)
    )
    result = cursor.fetchone()

    if not result or result[0] <= 0:
        return jsonify({"error": "Goodie out of stock"}), 400

    try:
        cursor.execute(
            "INSERT INTO distributions (employee_id, goodie_id) VALUES (%s, %s)",
            (data["employee_id"], data["goodie_id"])
        )
        cursor.execute(
            "UPDATE goodies SET quantity_available = quantity_available - 1 WHERE goodie_id=%s",
            (data["goodie_id"],)
        )
        conn.commit()
        return jsonify({"message": "Goodie distributed successfully"})
    except:
        return jsonify({"error": "Goodie already distributed"}), 400
