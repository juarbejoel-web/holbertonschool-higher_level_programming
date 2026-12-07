#!/usr/bin/python3
"""A simple REST API built with Flask that stores users in memory."""
from flask import Flask, jsonify, request

app = Flask(__name__)

users = {}


@app.route("/")
def home():
    """Return a welcome message for the root URL."""
    return "Welcome to the Flask API!"


@app.route("/data")
def data():
    """Return a JSON list of all stored usernames."""
    return jsonify(list(users.keys()))


@app.route("/status")
def status():
    """Return OK to show the API is running."""
    return "OK"


@app.route("/users/<username>")
def get_user(username):
    """Return the full user object, or a 404 error if it does not exist."""
    user = users.get(username)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)


@app.route("/add_user", methods=["POST"])
def add_user():
    """Add a new user from the JSON body and return a confirmation."""
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return jsonify({"error": "Invalid JSON"}), 400
    username = body.get("username")
    if not username:
        return jsonify({"error": "Username is required"}), 400
    if username in users:
        return jsonify({"error": "Username already exists"}), 409
    users[username] = body
    return jsonify({"message": "User added", "user": body}), 201


if __name__ == "__main__":
    app.run()
