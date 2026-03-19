from flask import Flask, request, jsonify
from flask_jwt_extended import (
    JWTManager, create_access_token,
    jwt_required, get_jwt_identity
)
import sqlite3
import bcrypt

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = 'secret123'

jwt = JWTManager(app)

# -------------------------------
# DATABASE SETUP
# -------------------------------
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password BLOB,
        role TEXT
    )
    ''')

    conn.commit()
    conn.close()

init_db()

# -------------------------------
# REGISTER API
# -------------------------------
@app.route('/register', methods=['POST'])
def register():
    data = request.json

    hashed_pw = bcrypt.hashpw(
        data['password'].encode('utf-8'),
        bcrypt.gensalt()
    )

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        (data['username'], hashed_pw, data.get('role', 'user'))
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "User registered successfully"})

# -------------------------------
# LOGIN API (FIXED)
# -------------------------------
@app.route('/login', methods=['POST'])
def login():
    data = request.json

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=?",
        (data['username'],)
    )

    user = cursor.fetchone()
    conn.close()

    if user and bcrypt.checkpw(
        data['password'].encode('utf-8'),
        user[2]
    ):
        # ✅ FIX: identity must be string
        token = create_access_token(identity=user[1])

        return jsonify(access_token=token)

    return jsonify({"error": "Invalid credentials"}), 401

# -------------------------------
# PROTECTED ROUTE
# -------------------------------
@app.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    username = get_jwt_identity()
    return jsonify({"username": username})

# -------------------------------
# ADMIN ROUTE (ROLE CHECK FROM DB)
# -------------------------------
@app.route('/admin', methods=['GET'])
@jwt_required()
def admin():
    username = get_jwt_identity()

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT role FROM users WHERE username=?",
        (username,)
    )

    result = cursor.fetchone()
    conn.close()

    if not result or result[0] != 'admin':
        return jsonify({"error": "Access denied"}), 403

    return jsonify({"message": "Welcome Admin!"})

# -------------------------------
# RUN APP
# -------------------------------
if __name__ == '__main__':
    app.run(debug=True)