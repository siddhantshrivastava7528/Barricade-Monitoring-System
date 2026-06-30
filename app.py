from flask import Flask
from flask import request
from flask import redirect
from flask import url_for

from flask_login import current_user

from database.models import *
from config import Config
from database.db import db, migrate, login_manager

from routes.auth import auth_bp
from routes.barricades import barricade_bp
from routes.admin import admin_bp
from routes.sectional import sectional_bp
from routes.api import api_bp
from routes.home import home_bp
from routes.committee import committee_bp
from routes.notifications import notifications_bp
from routes.security import security_bp

from database.notification import Notification


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    # ------------------------------------
    # Initialize Extensions
    # ------------------------------------

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # ------------------------------------
    # Register Blueprints
    # ------------------------------------

    app.register_blueprint(auth_bp)
    app.register_blueprint(home_bp)
    app.register_blueprint(barricade_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(sectional_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(committee_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(
        security_bp,
        url_prefix="/security"
    )

    # =====================================================
    # Force Password Reset on First Login
    # =====================================================

    @app.before_request
    def force_password_reset():

        if not current_user.is_authenticated:
            return

        allowed_endpoints = {

            "auth.login",
            "auth.logout",
            "auth.reset_password",
            "static"

        }

        if request.endpoint in allowed_endpoints:
            return

        if current_user.first_login:

            return redirect(
                url_for("auth.reset_password")
            )

    # =====================================================
    # Global Notification Count
    # =====================================================

    @app.context_processor
    def notification_count():

        if current_user.is_authenticated:

            unread = Notification.query.filter_by(
                user_id=current_user.id,
                is_read=False
            ).count()

        else:

            unread = 0

        return {
            "unread_notifications": unread
        }

    return app