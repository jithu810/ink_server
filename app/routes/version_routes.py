from flask import Blueprint, jsonify
import os

version_bp = Blueprint('version_bp', __name__)

@version_bp.route('/', methods=['GET'])
def get_version():
    version_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), '..', 'version.txt')
    try:
        with open(version_file, 'r') as f:
            version = f.read().strip()
    except FileNotFoundError:
        version = "0.0.0"  # fallback if file missing
    return jsonify({"version": version})