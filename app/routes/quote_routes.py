from flask import Blueprint, jsonify
from ..services.quote_service import generate_ai_quote

quote_bp = Blueprint('quote_bp', __name__)

@quote_bp.route('/', methods=['GET'])
def get_quote():
    quote_data = generate_ai_quote()
    
    response = {
        "status": 200,
        "message": "Quote fetched successfully" if quote_data["source"]=="AI" else "Fallback quote used",
        "data": quote_data
    }
    
    return jsonify(response), 200
