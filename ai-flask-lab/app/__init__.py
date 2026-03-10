from flask import Flask
from flask_cors import CORS
from .routes import api
from .errors import register_error_handlers
from .logging_config import configure_logging


def create_app() -> Flask:
    app = Flask(__name__)

    CORS(app)
    configure_logging(app)
    app.register_blueprint(api)
    register_error_handlers(app)

    return app
