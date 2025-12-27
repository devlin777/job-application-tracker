from flask import Flask, jsonify, request
import sqlite3
from database import get_connection
from database import create_table

app = Flask(__name__)
create_table()

@app.route("/")
@app.route("/applications", methods=["POST"])
def add_application():
    data = request.get_json()

    company = data.get("company")
    role = data.get("role")
    status = data.get("status")
    applied_date = data.get("applied_date")

    if not company or not role or not status or not applied_date:
        return jsonify({"error": "All fields are required"}), 400

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO applications (company, role, status, applied_date)
        VALUES (?, ?, ?, ?)
    """, (company, role, status, applied_date))

    conn.commit()
    conn.close()

    return jsonify({"message": "Application added successfully"}), 201

@app.route("/applications", methods=["GET"])
def get_applications():
    conn = sqlite3.connect("applications.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM applications")
    rows = cursor.fetchall()

    conn.close()

    applications = []
    for row in rows:
        applications.append({

            "id": row[0],
            "company": row[1],
            "role": row[2],
            "status": row[3],
            "applied_date": row[4]
        })

    return jsonify(applications)

@app.route("/applications/<int:id>", methods=["PUT"])
def update_application(id):
    data = request.get_json()

    conn = sqlite3.connect("applications.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE applications
        SET company = ?, role = ?, status = ?, applied_date = ?
        WHERE id = ?
    """, (
        data["company"],
        data["role"],
        data["status"],
        data["applied_date"],
        id
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Application updated successfully"})

@app.route("/applications/<int:id>", methods=["DELETE"])
def delete_application(id):
    conn = sqlite3.connect("applications.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM applications WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Application deleted successfully"})
   
def home():
    return jsonify({"message": "Job Application Tracker API is running"})

if __name__ == "__main__":
    app.run(debug=True)
