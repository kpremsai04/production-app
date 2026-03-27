from flask import Flask
from .config import Config
from .extensions import db, migrate, redis_client
from .routes import main
from .utils.logger import setup_logger

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    setup_logger(app)

    db.init_app(app)
    migrate.init_app(app, db)
    redis_client.init_app(app)

    app.register_blueprint(main)

    @app.route("/health")
    def health():
        return {"status": "healthy"}, 200

    return app
