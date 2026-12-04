from flask import Flask

from app.config import Config
from app.routes import home_bp


def create_app(config_class=Config):
    """Fábrica de aplicación Flask."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    app.register_blueprint(home_bp)

    return app
