from flask import Flask, jsonify, request
from flask_cors import CORS
from db import get_connection

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({
        "message": "CAD-UPS Backend API is running successfully"
    })

@app.route("/api/programs", methods=["GET"])
def get_programs():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT *
        FROM university_programs
    """

    cursor.execute(query)
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(rows)

@app.route("/api/summary", methods=["GET"])
def get_summary():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            COUNT(*) AS total_programs,
            COUNT(DISTINCT University) AS total_universities,
            ROUND(AVG(Tuition_Fee_AUD), 2) AS average_tuition,
            ROUND(AVG(Overall_Score), 2) AS average_score
        FROM university_programs
    """)

    summary = cursor.fetchone()

    cursor.close()
    conn.close()

    return jsonify(summary)

@app.route("/api/top-programs", methods=["GET"])
def get_top_programs():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            University,
            Country,
            City,
            Program,
            Field,
            Level,
            Tuition_Fee_AUD,
            Ranking_Score,
            Employment_Rate,
            Average_Salary_AUD,
            Overall_Score
        FROM university_programs
        ORDER BY Overall_Score DESC
        LIMIT 10
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(rows)

@app.route("/api/average-fee-by-field", methods=["GET"])
def average_fee_by_field():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            Field,
            ROUND(AVG(Tuition_Fee_AUD), 2) AS average_fee
        FROM university_programs
        GROUP BY Field
        ORDER BY average_fee DESC
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(rows)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)