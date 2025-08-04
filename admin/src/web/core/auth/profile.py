from flask import flash, session
from flask import redirect
from flask import Blueprint
from flask import render_template, url_for
from src.web.core.auth import get_user_by_id
from src.web.core.auth import get_user_by_email
from src.web.core.auth import auth
from src.web.handlers.auth import is_logged
from src.web.core.auth import save_user_change
from flask import request

# Crear un Blueprint para las rutas relacionadas con el perfil
bp = Blueprint("profile", __name__, url_prefix="/profile")


@bp.route("/")
def profile():
    """
    Renderiza la página de perfil del usuario actual.

    return:
        str: El template renderizado de la página de perfil del usuario.
    """
    if not is_logged(session):
        return render_template("user/login.html")

    user_id = session.get("user_id")

    user = get_user_by_id(user_id)

    return render_template("user/profile.html", user=user)


@bp.route("/edit")
def edit_profile():
    """
    Renderiza el formulario de edición del perfil del usuario actual.

    return:
        str: El template renderizado del formulario de edición del perfil del usuario.
    """
    user_id = session.get("user_id")

    user = get_user_by_id(user_id)

    return render_template("edit_profile.html", user=user)
