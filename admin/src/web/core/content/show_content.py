from src.web.core import content
from flask import Blueprint,flash,redirect,url_for
from flask import request, abort,render_template, session
from src.web.core.database import db
from src.web.handlers import auth as authoritation
from datetime import datetime
from src.web.core.auth.auth import auth
from src.web.handlers import validate
 
bp = Blueprint("content", __name__, url_prefix="/content")

@bp.route("/show_register_content")
def show_register():
    """
    Renderiza el formulario de registro de contenido.

    Args:
        Ninguno.

    Returns:
        str: Formulario de registro de contenido.
    """
    if not authoritation.has_permission("content_new"):
        return abort(401)

    return render_template("content/register.html")

@bp.route("/list_content")
def list_content():
    """
    Renderiza la lista de contenidos.

    Args:
        Ninguno.

    Returns:
        str: Lista de contenidos.
    """
    if not authoritation.has_permission("content_index"):
        return abort(401)
    page = request.args.get("page", 1, type=int)
    per_page = 6
    query = request.args.get("query")
    search_method = request.args.get("search_method")
    order_method = request.args.get("order_method")

    query_obj = content.get_contents_query()

    if query:
        if search_method == "Title":
            query_obj = query_obj.filter(content.Content.title.ilike(f"%{query}%"))
        elif search_method == "User":
            query_obj = query_obj.join(content.Content.user).filter(auth.User.name.ilike(f"%{query}%"))
        elif search_method == "State":
            query_obj = query_obj.filter(content.Content.state.ilike(f"%{query}%"))
    
    if order_method == "title_asc":
        query_obj = query_obj.order_by(content.Content.title.asc())
    elif order_method == "title_desc":
        query_obj = query_obj.order_by(content.Content.title.desc())
    elif order_method == "state_asc":
        query_obj = query_obj.order_by(content.Content.state.asc())
    elif order_method == "state_desc":
        query_obj = query_obj.order_by(content.Content.state.desc())
    elif order_method == "user_asc":
        query_obj = query_obj.join(content.Content.user).order_by(auth.User.name.asc())
    elif order_method == "user_desc":
        query_obj = query_obj.join(content.Content.user).order_by(auth.User.name.desc())
    
    pagination = query_obj.paginate(page=page, per_page=per_page)
    contents = pagination.items
        
    return render_template(
        "content/list_content.html",
        contents=contents,     
        pagination=pagination, 
        query=query, 
        search_method=search_method,
        order_method=order_method
    )

@bp.route("/register", methods=["POST"])
def register_content():
    """
    Registra un contenido en la base de datos.

    Captura los datos del formulario y los valida. Si los datos son válidos, crea un nuevo contenido en la base de datos.

    Args:
        Ninguno.

    Returns:
        str: Redirige a la página de contenido con un mensaje de éxito, o muestra mensajes de error si corresponde.
    """

    if not authoritation.has_permission("content_new"):
        return abort(401)
   
    if not validate.validate_content_form(request.form):
        return render_template("content/register.html")
    title = request.form.get("title")
    body = request.form.get("body")
    pompadour = request.form.get("pompadour")
    state = request.form.get("state")

    if not title or not body or not pompadour or not state:
        flash("Todos los campos son obligatorios", "error")

    if state=="Publicado":
       content.create_content(
        title=title,
        body=body,
        pompadour=pompadour,
        user = auth.get_user_by_id(session["user_id"]),
        state=state,
        created_at=datetime.now(),
        updated_at=datetime.now(),
        published_at=datetime.now()
        )
    else:
        content.create_content(
            title=title,
            body=body,
            pompadour=pompadour,
            user = auth.get_user_by_id(session["user_id"]),
            state=state,
            created_at=datetime.now(),
            updated_at=datetime.now(),
        )

    flash("Contenido registrado con éxito", "success")
    return render_template("content/register.html")
@bp.route("/delete_content/<int:content_id>", methods=["POST"])
def delete_content(content_id):
    """
    Elimina un contenido de la base de datos.

    Captura el ID del contenido a eliminar y lo elimina de la base de datos.

    Args:
        Ninguno.

    Returns:
        str: Redirige a la página de contenido con un mensaje de éxito.
    """
    if not authoritation.has_permission("content_destroy"):
        return abort(401)

    content.delete_content_by_id(content_id)

    flash("Contenido eliminado con éxito", "success")
    return redirect(url_for("content.list_content"))   

@bp.route("/show_update_content/<int:content_id>", methods=["POST", "GET"])
def show_edit(content_id):
    """
    Renderiza el formulario de actualización de contenido.

    Captura el ID del contenido a actualizar y lo muestra en el formulario.

    Args:
        Ninguno.

    Returns:
        str: Formulario de actualización de contenido.
    """
    if not authoritation.has_permission("content_update"):
        return abort(401)

    content_show = content.get_content_by_id(content_id)

    
    return render_template("content/update_content.html", content=content_show)

@bp.route("/update_content/<int:content_id>", methods=["POST"])
def update_content(content_id):
    """
    Actualiza un contenido en la base de datos.

    Captura los datos del formulario y los valida. Si los datos son válidos, actualiza el contenido en la base de datos.

    Args:
        Ninguno.

    Returns:
        str: Redirige a la página de contenido con un mensaje de éxito, o muestra mensajes de error si corresponde.
    """
    if not authoritation.has_permission("content_update"):
        return abort(401)
   
    if not validate.validate_content_form(request.form): 
        return redirect(url_for("content.show_edit", content_id=content_id))
    
    content_update = content.get_content_by_id(content_id)
    content_update.title = request.form.get("title")
    content_update.body = request.form.get("body")
    content_update.pompadour = request.form.get("pompadour")
    if not content_update.state == "Publicado" and request.form.get("state") == "Publicado":
        content_update.state = request.form.get("state")
        content_update.published_at = datetime.now()
    content_update.state = request.form.get("state")
    content_update.updated_at = datetime.now()
    content.update_content(
        content_update
    )

    flash("Contenido actualizado con éxito", "success")
    return redirect(url_for("content.list_content"))

@bp.route("/show_content/<int:content_id>")
def show_content(content_id):
    """
    Renderiza la vista de un contenido.

    Captura el ID del contenido a mostrar y lo muestra en la vista.

    Args:
        Ninguno.

    Returns:
        str: Vista de un contenido.
    """
    if not authoritation.has_permission("content_show"):
        return abort(401)

    content_show = content.get_content_by_id(content_id)
    return render_template("content/show_content.html", content=content_show)