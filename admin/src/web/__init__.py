from flask import Flask
from flask import session, render_template, redirect, url_for, flash
from src.web.handlers import error
from src.web.core import database
from src.web.core.auth import auth as authoritation
from src.web.handlers.auth import is_admin, is_logged, this_id_is_admin, has_permission
from src.web.handlers import ecuestre as ecuestre_handler
from src.web.core.config import config
from src.web.core import seeds
import os

# blueprints
from src.web.core.contact.contact import bp as contact_bp
from src.web.core.auth.register import bp as auth_bp
from src.web.core.rider.routes import bp as rider_bp
from src.web.core.rider_payment.routes import bp as rider_payment_bp
from src.web.core.auth.profile import bp as profile_bp
from src.web.core.ecuestre.list_horses import horse_url

from src.web.core.api.issue import bp as issue_api_bp
from src.web.core.content.show_content import bp as content_bp

from src.web.core.stats import show_stats
from src.web.core.api.articles import bp as articles_bp
from src.web.core.auth import auth
from src.web.core.reports import show_reports

from src.web.core.auth import bcrypt
from src.web.core.ecuestre import ecuestre
from src.web.core.ecuestre import list_horses


from src.web.storage import Storage
from datetime import timedelta
import click
from src.web.core.members import show_member
from src.web.core.payments import show_payments
from src.web.storage import Storage
from src.web.oauth import oauth
from flask_cors import CORS


def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)

    app.secret_key = "your_secret_key"

    app.jinja_env.globals.update(horse_url=horse_url)

    app.config.from_object(config[env])
  
    bcrypt.init_app(app)

    app.config["GOOGLE_ID"] = os.getenv("GOOGLE_ID")
    app.config["GOOGLE_SECRET"] = os.getenv("GOOGLE_SECRET")

    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": "*",
                "methods": ["POST", "OPTIONS"],
                "allow_headers": ["Content-Type", "Authorization"],
            }
        },
    )

    oauth.init_app(app)
    oauth.register(
        name="google",
        server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
        client_kwargs={"scope": "openid email profile"},
    )

    # Se inicializa el storage
    storage = Storage()
    storage.init_app(app)

   
    @app.context_processor
    def inject_is_admin():
        return dict(is_admin=is_admin(session))

    # Se inyecta la función is_logged en el contexto de la aplicación
    @app.context_processor
    def inject_is_logged():
        return dict(is_logged=is_logged(session))

    @app.context_processor
    def inject_has_permission():
        return dict(has_permission=has_permission)

    @app.template_filter("this_id_is_admin")
    def this_id_is_admin_filter(user_id):
        return this_id_is_admin(user_id)

    # Blueprints
    app.register_blueprint(authoritation.bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(contact_bp)  
    app.register_blueprint(ecuestre.bp)
    app.register_blueprint(rider_payment_bp)
    app.register_blueprint(rider_bp)
    app.register_blueprint(show_member.bp)
    app.register_blueprint(list_horses.bp)
    app.register_blueprint(content_bp)
    app.register_blueprint(show_stats.bp)
    app.register_blueprint(articles_bp)
    app.register_blueprint(issue_api_bp)
    app.register_blueprint(show_reports.bp)

    app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(
        days=3
    )  # La sesión durará 3 días
    app.register_blueprint(show_payments.bp)

    @app.route("/")
    def home():
        if is_logged(session):
            return render_template("home.html")
        flash("Usuario bloqueado o no encontrado", "warning")
        return redirect(url_for("auth.login"))

    app.register_blueprint(auth_bp)

    @app.route("/login")
    def login():
        return render_template("login.html")

    app.register_error_handler(401, error.error_not_allowed)
    app.register_error_handler(404, error.error_not_found)
    database.init_app(app)

    with app.app_context():
        database.reset_db()
        seeds.run()

    @app.cli.command(
        name="resetdb"
    )  # Esta decorador me permite crear comandos de flask
    def resedb():
        """
        resetea la base de datos
        """
        database.reset_db()

    @app.cli.command(name="seed-db")
    def seed_db():
        seeds.run()

    @app.cli.command(name="seed-role-db")
    def seed_role_db():
        seeds.role_user_run()

    @app.cli.command(name="seed-member")
    def seed_db_member():
        seeds.member_run()
        print("todo piola")

    @app.cli.command(name="seed-payment")
    def seed_db_payment():
        seeds.payment_run()

    return app
