from flask import Blueprint, request, jsonify
from utils.db import get_db_connection

employee_bp = Blueprint("employee", __name__, url_prefix="/employee")

@employee_bp.route("/add", methods=["POST"])
def add_employee():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO employees (name, email, department)
    VALUES (%s, %s, %s)
    """
    cursor.execute(query, (data["name"], data["email"], data["department"]))
    conn.commit()

    return jsonify({"message": "Employee added successfully"})

@employee_bp.route("/all", methods=["GET"])
def get_all_employees():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM employees")
    return jsonify(cursor.fetchall())
