from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required

items_bp = Blueprint("items", __name__, url_prefix="/items")

@items_bp.route("/", methods=["GET"])
@jwt_required()
def get_items():
    return jsonify(data=["Item 1", "Item 2", "Item 3"])
