from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from app import db
from models.user import User

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    user = User(username=data["username"], password=data["password"])
    db.session.add(user)
    db.session.commit()
    return jsonify(msg="Usuario registrado")

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    user = User.query.filter_by(username=data["username"]).first()

    if not user or user.password != data["password"]:
        return jsonify(msg="Credenciales inválidas"), 401

    token = create_access_token(identity=user.id)
    return jsonify(access_token=token)
