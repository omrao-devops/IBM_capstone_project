from flask import Blueprint, jsonify, request, abort
from datetime import date

from service.models import Account, db

api_bp = Blueprint("api", __name__)


@api_bp.route("/health", methods=["GET"])
def health_check():
    return jsonify(status="OK"), 200


@api_bp.route("/accounts", methods=["POST"])
def create_account():
    data = request.get_json()

    if not data:
        abort(400, description="Request body must be JSON")

    required_fields = ["name", "email", "address", "date_joined"]
    for field in required_fields:
        if field not in data:
            abort(400, description=f"Missing field: {field}")

    account = Account(
        name=data["name"],
        email=data["email"],
        address=data["address"],
        phone_number=data.get("phone_number"),
        date_joined=date.fromisoformat(data["date_joined"]),
    )

    account.create()
    return jsonify(account.to_dict()), 201


@api_bp.route("/accounts", methods=["GET"])
def list_accounts():
    accounts = Account.find_all()
    return jsonify([account.to_dict() for account in accounts]), 200


@api_bp.route("/accounts/<int:account_id>", methods=["GET"])
def get_account(account_id):
    account = Account.find_by_id(account_id)
    if not account:
        abort(404, description="Account not found")

    return jsonify(account.to_dict()), 200


@api_bp.route("/accounts/<int:account_id>", methods=["PUT"])
def update_account(account_id):
    account = Account.find_by_id(account_id)
    if not account:
        abort(404, description="Account not found")

    data = request.get_json()
    if not data:
        abort(400, description="Request body must be JSON")

    for field in ["name", "email", "address", "phone_number", "date_joined"]:
        if field in data:
            if field == "date_joined":
                setattr(account, field, date.fromisoformat(data[field]))
            else:
                setattr(account, field, data[field])

    account.update()
    return jsonify(account.to_dict()), 200


@api_bp.route("/accounts/<int:account_id>", methods=["DELETE"])
def delete_account(account_id):
    account = Account.find_by_id(account_id)
    if not account:
        abort(404, description="Account not found")

    account.delete()
    return "", 204
