from flask import Blueprint, request, jsonify
from utils.db import get_db_connection

goodie_bp = Blueprint("goodie", __name__, url_prefix="/goodie")

@goodie_bp.route("/add", methods=["POST"])
def add_goodie():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO goodies (goodie_name, quantity_available)
    VALUES (%s, %s)
    """
    cursor.execute(query, (data["goodie_name"], data["quantity"]))
    conn.commit()

    return jsonify({"message": "Goodie added"})

@goodie_bp.route("/all", methods=["GET"])
def get_goodies():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM goodies")
    return jsonify(cursor.fetchall())
