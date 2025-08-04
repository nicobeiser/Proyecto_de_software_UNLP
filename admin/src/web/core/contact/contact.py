from flask import Blueprint
from src.web.core.issue import get_issues
from src.web.core.issue import get_issue_by_id
from src.web.core.issue import add_comment_ser, assign_state_ser
from src.web.core.issue import delete_issue
from src.web.core.issue import Issue
from flask import render_template
from flask import request, abort
from flask import redirect, url_for
from src.web.handlers import auth


bp = Blueprint("contact", __name__, url_prefix="/contact")


@bp.route("/issue/<int:id>")
def view_issue(id):
    """
    Muestra los detalles de un issue.
    return:
        Response: Renderiza la plantilla de detalles de un issue.
    """
    if not auth.has_permission("contact_show"):
        return abort(401)
    issue = Issue.query.get_or_404(
        id
    )  # Busca el issue por ID o devuelve 404 si no existe
    return render_template("contact/issue_details.html", issue=issue)


@bp.route("/check_issues", methods=["GET"])
def check_issues(methods=["GET"]):
    """
    muestra la lista de issues.
    args:
        order_by (str): ordenar por fecha de creación, 'asc' o 'desc'.
        state (str): filtrar por estado del issue.
    return:
        Response: Renderiza la plantilla de lista de issues.
    """
    if not auth.has_permission("contact_index"):
        return abort(401)
    query_obj = get_issues()
    page = request.args.get("page", 1, type=int)
    per_page = 6
    order_by = request.args.get("order_by", "asc")
    state_filter = request.args.get("state", None)

    if order_by == "asc":
        query_obj = query_obj.order_by(Issue.created_at.asc())
    elif order_by == "desc":
        query_obj = query_obj.order_by(Issue.created_at.desc())

    if state_filter:
        query_obj = query_obj.filter(Issue.status == state_filter)

    pagination = query_obj.paginate(page=page, per_page=per_page)

    issues = pagination.items

    states = ["sin comenzar", "en proceso", "resuelto"]  # Lista de estados disponibles
    return render_template(
        "contact/check_issues.html",
        issues=issues,
        pagination=pagination,
        order_by=order_by,
        state_filter=state_filter,
        states=states,
    )


@bp.route("/add_comment", methods=["POST"])
def add_comment():
    """
    Agrega un comentario a un issue.
    args:
        issue_id (int): ID del issue.
        comment (str): Comentario a agregar.
    return:
        Response: Redirecciona a la lista de issues.
    """

    if not auth.has_permission("contact_update"):
        return abort(401)
    issue_id = request.form.get("issue_id")
    comment = request.form.get("comment")
    if len(comment) > 255:
        return "El comentario es muy largo, el maximo de caracteres es 255", 400

    if not issue_id or not comment:
        return "Faltan datos para procesar el comentario", 400

    # Buscar el issue en la base de datos
    issue = Issue.query.get(issue_id)
    if not issue:
        return f"Issue con ID {issue_id} no encontrado", 404
    add_comment_ser(comment, issue_id)
    return redirect(url_for("contact.check_issues"))


@bp.route("/assign_state", methods=["POST"])
def assign_state():
    """
    Asigna un estado a un issue.
    args:
        issue_id (int): ID del issue.
        state (str): Estado a asignar.
    return:
        Response: Redirecciona a la lista de issues.
    """
    if not auth.has_permission("contact_update"):
        return abort(401)
    issue_id = request.form.get("issue_id")
    state = request.form.get("state")
    if not issue_id or not state:
        return "Faltan datos para procesar el estado", 400

    # Buscar el issue en la base de datos
    issue = Issue.query.get(issue_id)
    if not issue:
        return f"Issue con ID {issue_id} no encontrado", 404
    assign_state_ser(state, issue_id)
    return redirect(url_for("contact.check_issues"))


@bp.route("/destroy_issue", methods=["POST"])
def destroy_issue():
    """
    Elimina un issue.
    args:
        issue_id (int): ID del issue.
    return:
        Response: Redirecciona a la lista de issues.
    """
    if not auth.has_permission("contact_destroy"):
        return abort(401)
    issue_id = request.form.get("issue_id")
    if not issue_id:
        return "Falta el ID del issue a eliminar", 400
    issue = Issue.query.get(issue_id)
    if not issue:
        return f"Issue con ID {issue_id} no encontrado", 404
    delete_issue(issue_id)
    return redirect(url_for("contact.check_issues"))
