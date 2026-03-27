from flask import Blueprint, request, jsonify
from .models import User
from .extensions import db

main = Blueprint("main", __name__)

@main.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    user = User(name=data["name"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"id": user.id, "name": user.name})

@main.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()
    return jsonify([{"id": u.id, "name": u.name} for u in users])
