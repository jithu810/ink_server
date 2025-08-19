from flask import Blueprint, jsonify
from ..services.db import session, Quote

quote_bp = Blueprint("quote_bp", __name__)

# Optional fallback if DB empty
fallback_quotes = [
    {"quote": "Believe in yourself!", "author": "Unknown"},
    {"quote": "Success is the sum of small efforts.", "author": "Robert Collier"}
]

@quote_bp.route("/", methods=["GET"])
def get_quote():
    # Fetch the latest inserted quote
    latest_quote = session.query(Quote).order_by(Quote.timestamp.desc()).first()

    if not latest_quote:
        fallback = fallback_quotes[0]  # choose first fallback
        return jsonify({
            "status": 200,
            "message": "Fallback quote used",
            "data": {"quote": fallback["quote"], "author": fallback["author"], "source": "fallback"}
        })

    return jsonify({
        "status": 200,
        "message": "Latest quote fetched successfully",
        "data": {
            "id": latest_quote.id,
            "quote": latest_quote.quote,
            "author": latest_quote.author,
            "source": latest_quote.source,
            "timestamp": latest_quote.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        }
    })
