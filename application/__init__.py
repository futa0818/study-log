import os
from flask import Flask
from .extensions import db, migrate

def create_app():
    app = Flask(__name__)

    app.config.from_object("config.Config")
    db.init_app(app)
    migrate.init_app(app, db)
    from . import models

    from application.routes.main import main_bp
    app.register_blueprint(main_bp)

    from application.routes.logs import logs_bp
    app.register_blueprint(logs_bp)

    return app