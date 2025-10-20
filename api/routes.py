from flask import Blueprint, jsonify
from services.mock_bss import get_customer_data

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route("/customer", methods=["GET"])
def customer_info():
    data = get_customer_data()
    return jsonify(data)
