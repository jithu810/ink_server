from flask import Flask
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    CORS(app)

    # Register routes
    from .routes.quote_routes import quote_bp
    from .routes.version_routes import version_bp

    app.register_blueprint(quote_bp, url_prefix='/quote')
    app.register_blueprint(version_bp, url_prefix='/version')

    return app
