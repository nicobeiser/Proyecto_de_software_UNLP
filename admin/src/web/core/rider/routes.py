from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    url_for,
    current_app,
    Response,
    jsonify,
    abort,
)
from src.web.core import rider as rider_module
from src.web.core import members as members_module
from src.web.core import ecuestre as horse_module
from src.web.core.rider.helpers import parse_responsible_parties_data, parse_riders_data
from src.web.handlers import auth as authoritation
from minio.error import S3Error
from src.web.handlers.validate import (
    validate_rider_form,
    validate_document_form,
    validate_job_proposal_form,
)

bp = Blueprint("rider", __name__, url_prefix="/rider")


def check_permission(permission):
    if not authoritation.has_permission(permission):
        abort(401)


@bp.get("/register-form")
def register_form():
    """
    Muestra el formulario de registro de jinete/amazona.

    return:
        Response: Renderiza la plantilla de registro de jinete/amazona.
    """
    check_permission("rider_new")
    check_permission("rider_show")
    return render_template("riders/register-rider.html")


@bp.post("/register")
def register():
    """
    Registra un nuevo jinete/amazona.
    params:
        form: Los datos del jinete/amazona.
    return:
        Response: Redirige a la página de detalles del jinete/amazona.
    """
    check_permission("rider_new")
    check_permission("rider_show")
    params = request.form.to_dict()

    params = parse_riders_data(params)

    params = parse_responsible_parties_data(params)

    rider = rider_module.get_rider_by_id(params.get("id"))

    if rider:
        flash("El jinete/amazona ya existe.", "error")
        return redirect("/rider")

    success = validate_rider_form(params)

    if not success:
        return redirect("/rider/register-form")

    rider = rider_module.create_rider(**params)
    return redirect(f"/rider/{rider.id}")


@bp.get("/")
def list_riders():
    """
    Muestra la lista de jinetes/amazonas.
    params:
        query (str): La cadena de búsqueda.
        search_method (str): El método de búsqueda.
        order_method (str): El método de ordenamiento.
        page (int): El número de página.
    return:
        Response: Renderiza la plantilla de lista de jinetes/amazonas.
    """
    check_permission("rider_index")
    query = request.args.get("query")
    search_method = request.args.get("search_method")
    order_method = request.args.get("order_method")
    page = request.args.get("page", 1, type=int)
    limit = 6

    pagination = rider_module.list_riders(
        limit, page, query, search_method, order_method
    )

    riders = pagination.items
    return render_template(
        "riders/list-riders.html",
        riders=riders,
        query=query,
        pagination=pagination,
        search_method=search_method,
        order_method=order_method,
    )


@bp.get("/<int:rider_id>")
def get_rider(rider_id):
    """
    Muestra los detalles de un jinete/amazona.
    params:
        rider_id (int): El ID del jinete/amazona.
        tab (str): La pestaña activa.
        doc_query (str): La cadena de búsqueda de documentos.
        doc_type (str): El tipo de documento.
        order_by (str): El método de ordenamiento.
        page (int): El número de página.
    return:
        Response: Renderiza la plantilla de detalles de un jinete/amazona.
    """
    check_permission("rider_show")
    tab = request.args.get("tab", default="default_tab")
    doc_query = request.args.get("doc_query")
    doc_type = request.args.get("doc_type")
    order_by = request.args.get("order_by")
    page = request.args.get("page", 1, type=int)
    limit = 10

    responsible_parties = rider_module.get_responsible_parties_by_rider_id(rider_id)
    rider = rider_module.get_rider_by_id(rider_id)
    rider_data = rider.__dict__
    rider_data["job_days"] = ", ".join(rider_data["job_days"])

    if rider_data["job_tutor_id"]:
        tutor = members_module.Member.query.get(rider_data["job_tutor_id"])
        rider_data["job_tutor_name"] = tutor.name if tutor else None
    else:
        rider_data["job_tutor_name"] = None

    if rider_data["job_horse_rider_id"]:
        horse_rider = members_module.Member.query.get(rider_data["job_horse_rider_id"])
        rider_data["job_horse_rider_name"] = horse_rider.name if horse_rider else None
    else:
        rider_data["job_horse_rider_name"] = None

    if rider_data["job_horse_id"]:
        horse = horse_module.Horse.query.get(rider_data["job_horse_id"])
        rider_data["job_horse_name"] = horse.name if horse else None
    else:
        rider_data["job_horse_name"] = None

    if rider_data["job_track_assistant_id"]:
        track_assistant = members_module.Member.query.get(
            rider_data["job_track_assistant_id"]
        )
        rider_data["job_track_assistant_name"] = (
            track_assistant.name if track_assistant else None
        )
    else:
        rider_data["job_track_assistant_name"] = None

    members = members_module.list_member()
    horses = horse_module.list_horse()
    documents = rider_module.get_documents_by_rider_id(
        rider_id,
        title=doc_query,
        doc_type=doc_type,
        order_by=order_by,
        page=page,
        limit=limit,
    )

    print(f"responsible_parties: {responsible_parties} / {rider.responsible_parties}")
    print(f"rider_data: {rider_data}")

    return render_template(
        "riders/rider.html",
        rider=rider_data,
        members=members,
        horses=horses,
        responsible_parties=responsible_parties,
        documents=documents,
        tab=tab,
    )


@bp.route("/documents/<int:rider_id>", methods=["POST"])
def upload_document(rider_id):
    """
    Sube un nuevo documento.
    params:
        rider_id (int): El ID del jinete/amazona.
        doc_title (str): El título del documento.
        doc_type (str): El tipo de documento.
        format (str): El formato del documento.
        source (str): La fuente del documento.
    return:
        Response: Redirige a la página de detalles del jinete/amazona.
    """
    check_permission("rider_new")
    check_permission("rider_show")
    doc_title = request.form.get("doc_title")
    doc_type = request.form.get("doc_type")
    format = request.form.get("format")
    source = (
        request.files.get("source") if format == "file" else request.form.get("source")
    )

    if not validate_document_form(doc_title, doc_type, format, source):
        return redirect(url_for("rider.get_rider", rider_id=rider_id, tab="documents"))

    if not doc_type or not format or not source:
        flash("Todos los campos son obligatorios.", "error")
        return redirect(url_for("rider.get_rider", rider_id=rider_id, tab="documents"))

    if format == "link" and not source.startswith(("http://", "https://")):
        source = f"http://{source}"

    rider_module.create_document(
        title=doc_title,
        doc_type=doc_type,
        format=format,
        source=source,
        rider_id=rider_id,
    )
    flash("Documento subido con éxito.", "success")
    return redirect(url_for("rider.get_rider", rider_id=rider_id, tab="documents"))


@bp.route("/documents/<int:document_id>/download", methods=["GET"])
def download_document(document_id):
    """
    Descarga un documento.
    params:
        document_id (int): El ID del documento.
    return:
        Response: El archivo descargado.
    """
    check_permission("rider_show")
    document = rider_module.get_document_by_id(document_id)
    if not document:
        flash("Documento no encontrado.", "error")
        return redirect(
            url_for("rider.get_rider", rider_id=document.rider_id, tab="documents")
        )

    if document.format != "file":
        flash("El documento no es un archivo descargable.", "error")
        return redirect(
            url_for("rider.get_rider", rider_id=document.rider_id, tab="documents")
        )

    client = current_app.storage.client
    bucket_name = "grupo39"

    try:
        # Obtener el archivo desde MinIO
        response = client.get_object(bucket_name, document.source)

        # Crear una respuesta de Flask con el archivo
        return Response(
            response,
            headers={
                "Content-Disposition": f'attachment; filename={document.source.split("/")[-1]}',
                "Content-Type": "application/octet-stream",
            },
        )
    except S3Error as e:
        flash(f"Error al descargar el documento: {e}", "error")
        return redirect(
            url_for("rider.get_rider", rider_id=document.rider_id, tab="documents")
        )


@bp.route("/documents/<int:document_id>/edit", methods=["GET", "POST"])
def edit_document(document_id):
    """
    Edita un documento.
    params:
        document_id (int): El ID del documento.
        form: Los datos del documento.
    return:
        Response: Redirige a la página de detalles del jinete/amazona.
    """
    check_permission("rider_update")
    check_permission("rider_show")
    document = rider_module.get_document_by_id(document_id)
    if request.method == "POST":
        print(f"{request.form}")
        title = request.form.get("title")
        doc_type = request.form.get("type")
        format = request.form.get("format")
        source = (
            request.files.get("source")
            if format == "file"
            else request.form.get("source")
        )

        try:
            rider_module.edit_document(document_id, title, doc_type, format, source)
            flash("Documento actualizado con éxito.", "success")
        except ValueError as e:
            flash(str(e), "error")

        return redirect(
            url_for("rider.get_rider", rider_id=document.rider_id, tab="documents")
        )
    return jsonify(
        {
            "title": document.title,
            "type": document.type,
            "format": document.format,
            "source": document.source,
        }
    )


@bp.route("/documents/<int:document_id>/delete", methods=["POST"])
def delete_document(document_id):
    """
    Elimina un documento.
    params:
        document_id (int): El ID del documento.
    return:
        Response: Redirige a la página de detalles del jinete/amazona.
    """
    check_permission("rider_destroy")
    check_permission("rider_show")
    rider_id = request.form.get("rider_id")
    rider_module.delete_document(document_id)
    flash("Documento eliminado con éxito.", "success")
    return redirect(url_for("rider.get_rider", rider_id=rider_id, tab="documents"))


@bp.post("/delete/<int:rider_id>")
def delete(rider_id):
    """
    Elimina un jinete/amazona.
    params:
        rider_id (int): El ID del jinete/amazona.
    return:
        Response: Mensaje de éxito o error.
    """
    check_permission("rider_destroy")
    check_permission("rider_show")
    if rider_module.get_rider_by_id(rider_id) is None:
        return "El jinete/amazona no existe."
    else:
        try:
            rider_module.delete_rider(rider_id)
            return "Jinete/amazona eliminado con éxito."
        except Exception as e:
            return f"Error al eliminar el jinete/amazona: {e}"


@bp.post("/update/<int:rider_id>")
def update(rider_id):
    """
    Actualiza un jinete/amazona.
    params:
        rider_id (int): El ID del jinete/amazona.
        form: Los datos del jinete/amazona.
    return:
        Response: Redirige a la página de detalles del jinete/amazona.
    """
    check_permission("rider_update")
    check_permission("rider_show")
    params = request.form.to_dict()
    rider = rider_module.get_rider_by_id(rider_id)

    if rider is None:
        return "El jinete/amazona no existe."

    params["id"] = rider_id

    params = parse_riders_data(params)

    success = validate_rider_form(params)

    if not success:
        return redirect(f"/rider/{rider_id}")

    params = parse_responsible_parties_data(params)

    rider = rider_module.update_rider(rider_id, **params)
    return redirect(f"/rider/{rider.id}")


@bp.route("/register_job_proposal", methods=["POST"])
def register_job_proposal_route():
    """
    Registra una propuesta de trabajo.
    params:
        rider_id (int): El ID del jinete/amazona.
        work_proposal (str): La propuesta de trabajo.
        condition (str): La condición.
        location (str): La ubicación.
        days (list): Los días de trabajo.
        teacher (int): El ID del profesor.
        horse_conductor (int): El ID del conductor de caballos.
        horse (int): El ID del caballo.
        assistant (int): El ID del asistente.
    return:
        Response: Redirige a la página de detalles del jinete/amazona.
    """
    check_permission("rider_new")
    rider_id = request.form.get("rider_id")
    work_proposal = request.form.get("work_proposal")
    condition = request.form.get("condition")
    location = request.form.get("location")
    days = request.form.getlist("days")
    teacher_id = request.form.get("teacher")
    horse_conductor_id = request.form.get("horse_conductor")
    horse_id = request.form.get("horse")
    assistant_id = request.form.get("assistant")

    params = {
        "rider_id": rider_id,
        "work_proposal": work_proposal,
        "condition": condition,
        "location": location,
        "days": days,
        "teacher_id": teacher_id,
        "horse_conductor_id": horse_conductor_id,
        "horse_id": horse_id,
        "assistant_id": assistant_id,
    }
    if not validate_job_proposal_form(params):
        return redirect(f"/rider/{rider_id}?tab=job_proposal")

    rider_module.register_job_proposal(
        rider_id,
        work_proposal,
        condition,
        location,
        days,
        teacher_id,
        horse_conductor_id,
        horse_id,
        assistant_id,
    )

    flash("Propuesta de trabajo registrada con éxito", "success")
    return redirect(f"/rider/{rider_id}?tab=job_proposal")
