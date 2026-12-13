
from flask import Flask, request, jsonify, session
import psycopg2
from psycopg2.extras import Json
from dotenv import load_dotenv
import os
import hmac

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

# PostgreSQL connection
def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database="brewhub_db",
        user="postgres",
        password=os.getenv("DB_PASSWORD"),
        port="5432"
    )


# Customer: Place Order
@app.route("/api/orders", methods=["POST"])
def place_order():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid order data"}), 400

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO orders
            (customer_name, phone, address, items, total)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING order_id
        """, (
            data["name"],
            data["phone"],
            data["address"],
            Json(data["items"]),
            data["total"]
        ))

        order_id = cur.fetchone()[0]
        conn.commit()

        cur.close()
        conn.close()

        return jsonify({
            "message": "Order saved successfully!",
            "order_id": order_id
        }), 201

    except Exception:
        return jsonify({"error": "Unable to save order"}), 500


@app.route('/health/live', methods=['GET'])
def liveness():
    return jsonify({"status": "alive"}), 200

# Admin: Login
@app.route("/api/admin/login", methods=["POST"])
def admin_login():
    data = request.get_json() or {}

    username = data.get("username", "")
    password = data.get("password", "")

    if (
        hmac.compare_digest(username, os.getenv("ADMIN_USERNAME", ""))
        and hmac.compare_digest(password, os.getenv("ADMIN_PASSWORD", ""))
    ):
        session.clear()
        session["admin_logged_in"] = True

        return jsonify({"message": "Login successful"})

    return jsonify({"error": "Invalid username or password"}), 401


# Admin: Logout
@app.route("/api/admin/logout", methods=["POST"])
def admin_logout():
    session.clear()
    return jsonify({"message": "Logged out successfully"})


# Admin: Fetch Orders and Statistics
@app.route("/api/admin/orders", methods=["GET"])
def get_orders():

    if not session.get("admin_logged_in"):
        return jsonify({"error": "Unauthorized"}), 401

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT order_id, customer_name, phone,
               address, items, total, order_status
        FROM orders
        ORDER BY order_id DESC
    """)

    orders = cur.fetchall()

    cur.execute("""
        SELECT
            COUNT(*),
            COALESCE(SUM(total), 0),
            COUNT(*) FILTER (WHERE order_status = 'Pending'),
            COUNT(*) FILTER (WHERE order_status = 'Delivered')
        FROM orders
    """)

    stats = cur.fetchone()

    cur.close()
    conn.close()

    order_list = []

    for order in orders:
        order_list.append({
            "order_id": order[0],
            "customer_name": order[1],
            "phone": order[2],
            "address": order[3],
            "items": order[4],
            "total": float(order[5]),
            "status": order[6]
        })

    return jsonify({
        "orders": order_list,
        "stats": {
            "total_orders": stats[0],
            "total_revenue": float(stats[1]),
            "pending_orders": stats[2],
            "delivered_orders": stats[3]
        }
    })


# Admin: Update Order Status
@app.route("/api/admin/orders/<int:order_id>/status", methods=["PUT"])
def update_status(order_id):

    if not session.get("admin_logged_in"):
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json() or {}
    status = data.get("status")

    if status not in ["Pending", "Preparing", "Delivered"]:
        return jsonify({"error": "Invalid status"}), 400

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE orders
        SET order_status = %s
        WHERE order_id = %s
    """, (status, order_id))

    if cur.rowcount == 0:
        conn.rollback()
        cur.close()
        conn.close()
        return jsonify({"error": "Order not found"}), 404

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message": "Order status updated"})


# Database Health Check
@app.route("/api/health/db")
def test_db():
    try:
        conn = get_db_connection()
        conn.close()

        return jsonify({
            "message": "BrewHub Database Connected Successfully!"
        })

    except Exception:
        return jsonify({
            "error": "Database connection failed"
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
