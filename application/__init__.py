import os
from flask import Flask
from .extensions import db, migrate, login_manager

def create_app():
    app = Flask(__name__)

    app.config.from_object("config.Config")
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    login_manager.login_view = "user.login"

    login_manager.login_message = "このページを表示するにはログインが必要です。"
    login_manager.login_message_category = "info"

    from . import models


    from application.routes.main import main_bp
    app.register_blueprint(main_bp)

    from application.routes.logs import logs_bp
    app.register_blueprint(logs_bp)

    from .routes.user import user_bp
    app.register_blueprint(user_bp)

    return app