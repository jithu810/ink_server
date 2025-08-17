from flask import Blueprint, jsonify

version_bp = Blueprint('version_bp', __name__)

@version_bp.route('/', methods=['GET'])
def get_version():
    return jsonify({"version": "1.0.0"})
