from flask import Blueprint, session
from flask import render_template, abort
from flask import request, redirect, url_for
from src.web.core.ecuestre import Horse
from src.web.core.ecuestre import get_horses_query
from flask import current_app
from src.web.handlers import ecuestre
from src.web.handlers.auth import has_permission

bp = Blueprint("horses", __name__, url_prefix="/horses")

def check_permission(permission):
    """
    Verifica si el usuario tiene el permiso especificado.
    
    args:
        permission (str): El nombre del permiso a verificar.
    
    return:
        None: Aborta la solicitud con un código de estado 401 si el usuario no tiene el permiso.
    """
    if not has_permission(permission):
        abort(401)

def horse_url(photo):
    """
    Genera una URL firmada para acceder a la foto de un caballo almacenada en MinIO.
    
    args:
        photo (str): El nombre del archivo de la foto del caballo.
    
    return:
        str: La URL firmada para acceder a la foto del caballo.
    """
    client = current_app.storage.client
    config = current_app.config
    if not photo:
        return default_horse_url(config)

    try:
        signed_url = client.presigned_get_object("grupo39", photo)
        return signed_url

    except Exception as e:
        return default_horse_url(config)

def default_horse_url(config):
    """
    Genera una URL por defecto para la foto de un caballo si no se encuentra la foto original.
    
    args:
        config (dict): La configuración de la aplicación.
    
    return:
        str: La URL por defecto para la foto del caballo.
    """
    protocol = "https" if config.get("MINIO_SECURE") else "http"
    return f"{protocol}://{config.get('MINIO_SERVER')}/grupo39/public/perro.jpeg"

@bp.route("/list")
def list_horses():
    """
    Renderiza la lista de caballos con opciones de búsqueda, ordenación y paginación.
    
    return:
        str: El template renderizado de la lista de caballos.
    """
    check_permission("ecuestre_index")
    page = request.args.get("page", 1, type=int)
    per_page = 6
    query = request.args.get("query", None)
    search_method = request.args.get("search_method", None)
    order_method = request.args.get("order_method", "name_asc")

    query_obj = get_horses_query()

    print(query,search_method)
    if query:
        if search_method == "Name":
            query_obj = query_obj.filter(Horse.name.ilike(f"%{query}%"))
        elif search_method == "TypeJyA":
            query_obj = query_obj.filter(Horse.type_jya.ilike(f"%{query}%"))
            

    if order_method == "name_asc":
        query_obj = query_obj.order_by(Horse.name.asc())
    elif order_method == "name_desc":
        query_obj = query_obj.order_by(Horse.name.desc())
    elif order_method == "birth_date_asc":
        query_obj = query_obj.order_by(Horse.birth_date.asc())
    elif order_method == "birth_date_desc":
        query_obj = query_obj.order_by(Horse.birth_date.desc())
    elif order_method == "entry_date_asc":
        query_obj = query_obj.order_by(Horse.entry_date.asc())
    elif order_method == "entry_date_desc":
        query_obj = query_obj.order_by(Horse.entry_date.desc())
    elif order_method == "veterinary_record_asc":
        query_obj = query_obj.order_by(Horse.veterinary_record.asc())
    elif order_method == "veterinary_record_desc":
        query_obj = query_obj.order_by(Horse.veterinary_record.desc())
    elif order_method == "photo_asc":
        query_obj = query_obj.order_by(Horse.horse_profile.asc())
    elif order_method == "photo_desc":
        query_obj = query_obj.order_by(Horse.horse_profile.desc())
    elif order_method == "planning_asc":
        query_obj = query_obj.order_by(Horse.horse_planning.asc())
    elif order_method == "planning_desc":
        query_obj = query_obj.order_by(Horse.horse_planning.desc())

    pagination = query_obj.paginate(page=page, per_page=3)
    horses = pagination.items
    print(horses)
    for horse in horses:
        horse.name = horse.name or "Sin nombre"
        horse.birth_date = horse.birth_date or "Fecha no disponible"
        horse.gender = horse.gender or "Desconocido"
        horse.breed = horse.breed or "Raza no especificada"
        horse.fur = horse.fur or "Pelaje no especificado"
        horse.buy_or_rent = horse.buy_or_rent or "Compra/Donación no especificada"
        horse.entry_date = horse.entry_date or "Fecha de ingreso no disponible"
        horse.asignated_seat = horse.asignated_seat or "Sede no asignada"
        horse.type_jya = horse.type_jya or "Tipo JyA no especificado"

    return render_template(
        "ecuestre/horses.html",
        horses=horses,
        pagination=pagination,
        query=query,
        search_method=search_method,
        order_method=order_method,
    )
