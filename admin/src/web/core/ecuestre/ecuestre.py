from flask import Blueprint
from flask import render_template
from flask import request
from flask import current_app, flash
from flask import redirect, url_for, session, abort
import ulid as u
from src.web.handlers.auth import is_ecuestre
from src.web.core import ecuestre
from src.web.core import members
from src.web.handlers import auth as authoritation
from src.web.handlers import validate

# Crear un Blueprint para las rutas relacionadas con ecuestre
bp = Blueprint("ecuestre", __name__, url_prefix="/ecuestre")


@bp.route("/")
def horses():
    """
    Renderiza la página de registro de caballos.

    return:
        str: El template renderizado de la página de registro de caballos.
    """
    all_members = members.get_all_members()
    if not is_ecuestre(session):
        return abort(401)
    return render_template("ecuestre/register_horse.html", members=all_members)


@bp.route("/extra_info/<int:horse_id>")
def extra_info(horse_id):
    """
    Muestra información adicional de un caballo.

    args:
        horse_id (int): El ID del caballo.

    return:
        str: El template renderizado con la información adicional del caballo o un mensaje de error si no se encuentra el caballo.
    """
    if not authoritation.has_permission("ecuestre_show"):
        return abort(401)
    horse = ecuestre.get_horse_by_id(horse_id)
    if horse:
        return render_template("ecuestre/extra_horse_info.html", horse=horse)
    else:
        return "Caballo no encontrado", 404


def upload_files(client, bucket_name):
    """
    Guarda los archivos en el bucket de MinIO y retorna un diccionario con los nombres de los archivos
    que fueron correctamente subidos.

    args:
        client: El cliente de MinIO.
        bucket_name (str): El nombre del bucket donde se guardarán los archivos.

    return:
        dict: Un diccionario con los nombres de los archivos subidos.
    """
    file_uploads = {
        "horse_profile": "horse_profile",
        "horse_photo": "horse_photo",
        "horse_planning": "horse_planning",
        "veterinary_record": "veterinary_record",
        "horse_evolution": "horse_evolution",
    }

    uploaded_files = {}

    for field_name, folder_name in file_uploads.items():

        file = request.files.get(field_name)

        # Verificamos si el archivo fue realmente subido (no solo que exista el campo)
        if file and file.filename != "":

            file.stream.seek(0, 2)  # Mueve el puntero al final del archivo
            size = (
                file.stream.tell()
            )  # Obtiene la posición del puntero (el tamaño del archivo)
            file.stream.seek(0)  # Regresa el puntero al principio del archivo

            ulid_str = str(u.new())
            file_name = f"{folder_name}/{ulid_str}-{file.filename}"

            # Subimos el archivo al bucket de MinIO
            client.put_object(
                bucket_name, file_name, file, size, content_type=file.content_type
            )

            # Guardamos el nombre del archivo subido en el diccionario
            uploaded_files[field_name] = file_name
    return uploaded_files


@bp.post("/register_horse")
def register_horse():
    """
    Registra un caballo en la base de datos.

    return:
        redirect: Redirige a la página de registro de caballos si la validación falla, de lo contrario redirige a la lista de caballos.
    """
    if not validate.validate_horse_form(
        request.form
    ):
        return redirect(url_for("ecuestre.horses"))

    name = request.form["name"]
    birth_date = request.form["birth_date"]
    gender = request.form["gender"]
    breed = request.form["breed"]
    fur = request.form["fur"]
    buy_or_rent = request.form["status"]
    asignated_seat = request.form["asigned_seat"]
    entry_date = request.form["entry_date"]
    trainer = members.get_member_by_id(request.form["trainer"])
    raider = members.get_member_by_id(request.form["raider"])
    type_jya = request.form["type_jya"]
    client = current_app.storage.client
    bucket_name = "grupo39"

    # Llama a la función para subir archivos y obtener sus nombres
    uploaded_files = upload_files(client, bucket_name)

    ecuestre.create_horse(
        name=name,
        birth_date=birth_date,
        gender=gender,
        breed=breed,
        fur=fur,
        buy_or_rent=buy_or_rent,
        entry_date=entry_date,
        asignated_seat=asignated_seat,
        trainer=trainer,
        raider=raider,
        type_jya=type_jya,
        horse_profile=uploaded_files.get("horse_profile"),
        horse_photo=uploaded_files.get("horse_photo"),
        horse_planning=uploaded_files.get("horse_planning"),
        veterinary_record=uploaded_files.get("veterinary_record"),
        horse_evolution = uploaded_files.get("horse_evolution")
    )

    flash("Caballo registrado con éxito", "success")
    return redirect(url_for("ecuestre.horses"))


@bp.route("/delete/<int:horse_id>", methods=["GET"])
def delete_horse(horse_id):
    """
    Elimina un caballo de la base de datos.

    args:
        horse_id (int): El ID del caballo a eliminar.

    return:
        redirect: Redirige a la lista de caballos.
    """
    if not authoritation.has_permission("ecuestre_destroy"):
        return abort(401)
    ecuestre.delete_horse(horse_id)
    return redirect(url_for("horses.list_horses"))


@bp.route("/edit/<int:horse_id>", methods=["GET"])
def edit_horse(horse_id):
    """
    Renderiza el formulario de edición de un caballo.

    args:
        horse_id (int): El ID del caballo a editar.

    return:
        str: El template renderizado del formulario de edición de caballo o un mensaje de error si no se encuentra el caballo.
    """
    members_all = members.get_all_members()
    if not authoritation.has_permission("ecuestre_update"):
        return abort(401)

    horse = ecuestre.get_horse_by_id(horse_id)
    if horse:
        return render_template(
            "ecuestre/edit_horse.html", horse=horse, members=members_all
        )
    else:
        return "Caballo no encontrado", 404


@bp.route("/update/<int:horse_id>", methods=["POST"])
def update_horse(horse_id):
    """
    Actualiza la información de un caballo en la base de datos.

    args:
        horse_id (int): El ID del caballo a actualizar.

    return:
        redirect: Redirige a la lista de caballos si la actualización es exitosa, de lo contrario muestra un mensaje de error.
    """
    if not authoritation.has_permission("ecuestre_update"):
        return abort(401)
    
    horse = ecuestre.get_horse_by_id(horse_id)

    
    if not validate.validate_horse_form(
        request.form
    ):
       return redirect (url_for("ecuestre.edit_horse", horse_id=horse_id))

    if horse:
        horse.name = request.form["name"]
        horse.birth_date = request.form["birth_date"]
        horse.gender = request.form["gender"]
        horse.breed = request.form["breed"]
        horse.fur = request.form["fur"]
        horse.buy_or_rent = request.form["status"]
        horse.asignated_seat = request.form["asigned_seat"]
        horse.entry_date = request.form["entry_date"]
        horse.trainer = members.get_member_by_id(request.form["trainer"])
        horse.raider = members.get_member_by_id(request.form["raider"])
        horse.type_jya = request.form["type_jya"]
        print(horse.type_jya)
        client = current_app.storage.client
        bucket_name = "grupo39"

        uploaded_files = upload_files(client, bucket_name)
        if uploaded_files.get("horse_photo"):
            horse.horse_photo = uploaded_files.get("horse_photo")
        if uploaded_files.get("horse_profile"):
            horse.horse_profile = uploaded_files.get("horse_profile")
        if uploaded_files.get("horse_planning"):
            horse.horse_planning = uploaded_files.get("horse_planning")
        if uploaded_files.get("veterinary_record"):
            horse.veterinary_record = uploaded_files.get("veterinary_record")
        if uploaded_files.get("horse_evolution"):
            horse.horse_evolution = uploaded_files.get("horse_evolution")
        ecuestre.save_horse_change(horse)

        

        return redirect(url_for("horses.list_horses"))
    else:
        return "Caballo no encontrado", 404
