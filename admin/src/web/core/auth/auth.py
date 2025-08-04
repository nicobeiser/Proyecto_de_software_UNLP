from flask import Blueprint
from flask import render_template
from flask import request, redirect, url_for
from flask import Blueprint
from flask import abort, flash
from flask import request, session
from flask import flash
import requests
import os
from src.web.handlers import validate
from src.web.core import auth
from src.web.core.auth import User, Role
from src.web.handlers import auth as authoritation
from src.web.oauth import oauth

bp = Blueprint("auth", __name__, url_prefix="/auth")


@bp.get("/")
def login():
    return render_template("user/login.html")

def verify_google_token(token):
    """
    verifica el token de google
    args:
        token (str): token de google
    returns:
        dict: información del usuario si el token es válido, None en caso contrario
    """
    
    # Verificar el token con Google
    
    url = f"https://oauth2.googleapis.com/tokeninfo?id_token={token}"
    response = requests.get(url)
    if response.status_code == 200:
        user_info = response.json()
        # Verificar que el token sea para nuestro CLIENT_ID
        if user_info["aud"] == "435804512542-l3l1kt5r3lcd170e3vmq7mfmrl55704c.apps.googleusercontent.com":
            return user_info
    return None

@bp.route("/login/google")
def googleLogin():
    """
    Inicia sesión con Google.
    return:
        str: Redirige a la página de inicio si la autenticación es exitosa, o muestra un mensaje de error si corresponde.
    """
    
    # Redirect to Google's authorization page
    redirect_uri = url_for("auth.googleCallback", _external=True)
    return oauth.google.authorize_redirect(redirect_uri=redirect_uri)

@bp.route("/signin/google", methods=["GET", "POST"])
def googleCallback():
    """
    Callback de Google para iniciar sesión.
    return:
        str: Redirige a la página de inicio si la autenticación es exitosa, o muestra un mensaje de error si corresponde.
    """
    token = oauth.google.authorize_access_token()
    user_info = token.get("userinfo")
    if user_info:
        user= auth.get_user_by_email(user_info["email"])
        if not user:
            user = auth.create_user(
                name=user_info["name"],
                email=user_info["email"],
                password="",
                active=False,
            )
            flash("Usuario creado con éxito. Por favor, espere a que un administrador active su cuenta.", "success")
            return redirect(url_for("auth.login"))
        session["username"] = user.name
        session["user_id"] = user.id
        session["roles"] = [role.name for role in user.roles]
        session.permanent = True
        if not user.active:
            flash("Usuario no autorizado. Por favor, espere a que un administrador active su cuenta.", "error")
            return redirect(url_for("auth.login"))
        return redirect(url_for("home"))
    else:
        flash("Error al iniciar sesión con Google.", "error")
        return redirect(url_for("auth.login"))
    
@bp.post("/authenticate")
def authenticate():
    """
    Autentica a un usuario con email y contraseña.
    return:
        str: Redirige a la página de inicio si la autenticación es exitosa, o muestra un mensaje de error si corresponde.
    """
    email = request.form.get("username")
    password = request.form.get("password")

    if not email or not password:
        # Si faltan datos, enviar mensaje de error y redirigir al login
        flash("Por favor, ingrese su correo electrónico y contraseña.", "error")
        return redirect(url_for("auth.login"))

    try:
        user = auth.get_user_by_email(email)
    except Exception as e:
        # Manejo de errores de conexión a la base de datos
        flash(
            "Error al conectar con la base de datos. Inténtelo de nuevo más tarde.",
            "error",
        )
        return redirect(url_for("auth.login"))

    if user:
        if not user.active:
            flash("Usuario bloqueado.", "danger")
            return redirect(url_for("auth.login"))
        elif auth.check_password(password, user.password):
            session["username"] = user.name
            session["user_id"] = user.id
            session["roles"] = [role.name for role in user.roles]
            session.permanent = True
            return redirect(url_for("home"))
        else:
            flash("Contraseña incorrecta.", "danger")
            return redirect(url_for("auth.login"))
    else:
        flash("Usuario no encontrado.", "danger")
        return redirect(url_for("auth.login"))


@bp.route("/users", methods=["GET"])
def list_users():
    """
    Lista los usuarios con paginación y filtros de búsqueda.

    Args:
        Ninguno.

    Returns:
        str: Renderiza el template con la lista de usuarios y la paginación.
    """
    if not authoritation.is_admin(session):
        return abort(401)

    # Obtener parámetros de Sbúsqueda, ordenación y paginación
    page = request.args.get("page", 1, type=int)
    per_page = 6
    query = request.args.get("query", None)
    search_method = request.args.get("search_method", None)
    order_method = request.args.get("order_method", "email_asc")

    query_obj = auth.get_users_query()

    if query:
        if search_method == "Mail":
            query_obj = query_obj.filter(User.email.contains(query))
        elif search_method == "Name":
            query_obj = query_obj.filter(User.name.contains(query))
        elif search_method == "Role":
            query_obj = query_obj.join(User.roles).filter(Role.name.contains(query))
        elif search_method == "Active":
            if query.lower() == "si":
                query_obj = query_obj.filter(User.active.is_(True))
            elif query.lower() == "no":
                query_obj = query_obj.filter(User.active.is_(False))

    if order_method == "email_asc":
        query_obj = query_obj.order_by(User.email.asc())
    elif order_method == "email_desc":
        query_obj = query_obj.order_by(User.email.desc())
    elif order_method == "created_at_asc":
        query_obj = query_obj.order_by(User.created_at.asc())
    elif order_method == "created_at_desc":
        query_obj = query_obj.order_by(User.created_at.desc())

    pagination = query_obj.paginate(page=page, per_page=per_page)
    users = pagination.items
    return render_template(
        "user/users.html",
        users=users,
        pagination=pagination,
        query=query,
        search_method=search_method,
        order_method=order_method,
    )


@bp.route("/delete/<int:user_id>", methods=["POST"])
def delete_user(user_id):
    """
    Elimina un usuario de la base de datos.

    Args:
        user_id (int): El ID del usuario a eliminar.

    Returns:
        str: Redirige a la lista de usuarios con un mensaje de éxito, o muestra un mensaje de error si corresponde.
    """
    if not authoritation.is_admin(session):
        return abort(401)
    user = auth.get_user_by_id(user_id)
    if user:
        auth.delete_user(user)
        return "", 204
    else:
        return "Usuario no encontrado", 404


@bp.route("/block/<int:user_id>", methods=["POST"])
def block_user(user_id):
    """
        Bloquea un usuario de la base de datos.
        args:
            user_id (int): El ID del usuario a bloquear.
        returns:
            str: Redirige a la lista de usuarios con un mensaje de éxito, o muestra un mensaje de error si corresponde.
    """
    if not authoritation.is_admin(session):
        return abort(401)
    user = auth.get_user_by_id(user_id)

    if user:
        for role in user.roles:
            if role.name == "System Admin":
                return "No puedes bloquear a un admidistrador del sistema", 403
        user.active = False
        auth.save_user_change(user)
        return "", 204  # Responder con un estado 204 No Content
    else:
        return "Usuario no encontrado", 404


@bp.route("/unblock/<int:user_id>", methods=["POST"])
def unblock_user(user_id):
    if not authoritation.is_admin(session):
        return abort(401)
    user = auth.get_user_by_id(user_id)
    if user:
        user.active = True
        auth.save_user_change(user)
        return "", 204


@bp.route("/edit/<int:user_id>", methods=["GET"])
def edit_user(user_id):
    if not authoritation.is_admin(session):
        return abort(401)
    user = auth.get_user_by_id(user_id)
    roles = auth.get_roles()
    if user:
        return render_template("user/edit_user.html", user=user, roles=roles)
    else:
        return "Usuario no encontrado", 404


@bp.route("/update/<int:user_id>", methods=["POST"])
def update_user(user_id):
    if not authoritation.is_admin(session):
        return abort(401)
    user = auth.get_user_by_id(user_id)
    email = request.form.get("email")
    if auth.get_user_by_email(email) and email != user.email:
        flash("Ya existe un usuario con ese email.", "danger")
        return render_template("user/edit_user.html", user=user, roles=auth.get_roles())
    if user:
        if not validate.validate_user_edit_form(request.form):
            return redirect(url_for("auth.edit_user", user_id=user_id))
        
        if (auth.get_user_by_alias(request.form.get("name")) and user.name not in request.form.get("name")):
            flash("Ya existe un usuario con ese alias.", "danger")
            return render_template("user/edit_user.html", user=user, roles=auth.get_roles())
        
        user.name = request.form.get("name")
        user.email = request.form.get("email")
        user.roles = [
            auth.get_role_by_id(int(role_id))
            for role_id in request.form.getlist("roles")
        ]
        auth.save_user_change(user)
        return redirect(url_for("auth.list_users"))
    else:
        return "Usuario no encontrado", 404


@bp.route("/edit_profile/<int:user_id>", methods=["GET", "POST"])
def edit_profile(user_id):
    user = auth.get_user_by_id(user_id)
    print(user)
    if request.method == "POST":
        if user:
            duplicated_user = auth.get_user_by_email(request.form.get("email"))
            if duplicated_user and duplicated_user.id != user.id:
                flash("El correo electrónico ya está en uso.", "danger")
                return render_template("edit_profile.html", user=user)
            if (auth.get_user_by_alias(request.form.get("name")) and user.name not in request.form.get("name")):
                flash("Ya existe un usuario con ese alias.", "danger")
                return render_template("edit_profile.html", user=user, roles=auth.get_roles())
            user.name = request.form.get("name")
            user.email = request.form.get("email")
            if not validate.validate_user_edit_form(request.form):
                return render_template("edit_profile.html", user=user)
            auth.save_user_change(user)
            session["username"] = user.name 
            session["email"] = user.email
            return redirect(url_for("profile.profile"))
        else:
            return "Usuario no encontrado", 404


@bp.get("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
