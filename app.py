from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

# Load users.json
USERS_FILE = os.path.join(os.path.dirname(__file__), "users.json")
with open(USERS_FILE, "r") as f:
    users = json.load(f)

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if email in users and users[email]["password"] == password:
        return jsonify({"status": "success"})
    else:
        return jsonify({"status": "failed", "message": "Invalid Email or Password"})
