from flask import Blueprint
from flask import render_template
from flask import request
from src.web.core import auth
from flask import flash
from flask import redirect
from src.web.core.auth import auth as authoritation
from flask import session, url_for
from src.web.handlers import validate


bp = Blueprint("register", __name__, url_prefix="/register")


@bp.get("/")
def register():
    """Renderiza el formulario de registro"""

    roles = auth.get_roles()
    return render_template("user/register.html", roles=roles)


@bp.post("/register_user")
def authenticate():
    """
    Registra un usuario en la base de datos
    """
    if not validate.validate_user_form(request.form):
        return redirect(url_for("register.register"))

    params = request.form
    user = auth.get_user_by_email(params["email"])


    if user:
        flash("Ya existe un usuario con ese mail", "error")
        return redirect(
            url_for("register.register")
        )  # Redirige de nuevo al formulario de registro

    if (auth.get_user_by_alias(params["alias"])):
        flash("Ya existe un usuario con ese alias", "error")
        return redirect(
            url_for("register.register")
        )  

   
    password = auth.hashing_password(params["password"])
    user = auth.create_user(
        email=params["email"], password=password, 
        name=params["alias"],
        roles=[auth.get_role_by_id(int(role_id)) for role_id in request.form.getlist("roles")]
    )
    

    flash("Usuario creado con éxito", "success")
    return redirect(url_for("register.register"))  # Redirige y muestra mensaje flash
