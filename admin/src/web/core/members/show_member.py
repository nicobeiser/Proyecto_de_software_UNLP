from flask import Flask
from flask import render_template, request, redirect, url_for, current_app
from src.web.core.members import (
    list_member,
    list_job,
    list_profession,
    create_member as create_member_in_db,
    get_members_query,
    update_member,
    exists_member_dni,
    exists_member_email,
)
from src.web.core.members import (
    delete_member as delete_member_in_db,
    get_members_by_name,
    get_members_by_surname,
    get_members_by_dni,
    get_members_by_email,
    get_members_by_date,
)
from flask import Blueprint,flash
import re
from src.web.handlers import validate
from src.web.core.members import Member
from src.web.core.database import db  ##Esta mal no? je, no logro pasar bien los datos!
from src.web import storage
import ulid as u
from src.web.core import auth as users_module

bp = Blueprint("members", __name__, url_prefix="/members")


@bp.route("/member_admin", methods=["GET"])
def member_admin():
    """
    Muestra el menú de administración de miembros con opciones de búsqueda, ordenamiento y paginación.

    Args:
        Ninguno.

    Returns:
        str: Renderiza la plantilla 'member_admin.html' con la lista de miembros, métodos de búsqueda,
        ordenamiento, y mensajes de error si corresponde.
    """

    page = request.args.get("page", 1, type=int)
    per_page = 6
    query = request.args.get("query", None)
    search_method = request.args.get("search_method")
    order_method = request.args.get("order_method", "name_asc")
    position_filter = request.args.get("position_filter")

    query_obj = get_members_query()
    professions = list_profession()
    jobs = list_job()

    
    if query:
        if search_method == "Name":
            query_obj = get_members_by_name(query)
        elif search_method == "Surname":
            query_obj = get_members_by_surname(query)
        elif search_method == "DNI":
            if not query.isdigit():  # Verifica que el string solo contenga dígitos
                return render_template(
                    "member/member_admin.html",
                    members=[],
                    professions=professions,
                    jobs=jobs,
                    pagination=query_obj.paginate(page=page, per_page=per_page),
                    query=query,
                    search_method=search_method,
                    order_method=order_method,
                    position_filter=position_filter,
                    error="Por favor, ingrese un DNI válido (solo números).",
                )
            query_obj = get_members_by_dni(
                query
            )  # Esta línea debe estar fuera del if
        elif search_method == "Email":
            query_obj = get_members_by_email(query)
        elif search_method == "date":
            query_obj = get_members_by_date(query)

    if order_method == "name_asc":
        query_obj = query_obj.order_by(Member.name.asc())
    elif order_method == "name_desc":
        query_obj = query_obj.order_by(Member.name.desc())
    elif order_method == "surname_asc":
        query_obj = query_obj.order_by(Member.surname.asc())
    elif order_method == "surname_desc":
        query_obj = query_obj.order_by(Member.surname.desc())
    elif order_method == "date_asc":
        query_obj = query_obj.order_by(Member.start_date.asc())
    elif order_method == "date_desc":
        query_obj = query_obj.order_by(Member.start_date.desc())

    if position_filter in [
        "Administrativo",
        "Terapeuta",
        "Conductor",
        "Auxiliar de Pista",
        "Herrero",
        "Veterinario",
        "Entrenador de caballos",
        "Domador",
        "Profesor de Equitación",
        "Docente de Capacitación",
        "Auxiliar de mantenimiento",
        "Otro",
    ]:
        query_obj = query_obj.filter(Member.job.has(description=position_filter))


    query_obj = query_obj.paginate(page=page, per_page=per_page)
    members = query_obj.items
    users = users_module.list_user()

    return render_template(
        "member/member_admin.html",
        members=members,
        professions=professions,
        jobs=jobs,
        pagination=query_obj,
        query=query,
        search_method=search_method,
        order_method=order_method,
        position_filter=position_filter,
        users=users,
    )


@bp.route("/delete_member/<int:id>", methods=["POST"])
def delete_member(id):
    """
    Elimina un miembro de la base de datos.

    Args:
        id (int): El ID del miembro a eliminar.

    Returns:
        Response: Redirige al menú de miembros.
    """

    delete_member_in_db(id)
    return redirect(url_for("members.member_admin"))


def upload_files(client, bucket_name):
    file_uploads = {"cv": "cv", "copy_dni": "copy_dni", "degree": "degree"}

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

            client.put_object(
                bucket_name, file_name, file, size, content_type=file.content_type
            )
            uploaded_files[field_name] = file_name
        else:
            uploaded_files[field_name] = " "

    return uploaded_files


@bp.route("/create_member", methods=["POST"])
def create_member():
    """
    Crea un nuevo miembro en la base de datos.

    Captura los datos del formulario y los envía a la base de datos.

    Args:
        Ninguno.

    Returns:
        Response: Redirige al menú de miembros tras crear el nuevo miembro.
    """
    if not validate.validate_member_form(request.form):
        return redirect(url_for("members.member_admin"))
    
    name = request.form["name"]
    surname = request.form["surname"]
    dni = request.form["dni"]
    address = request.form["address"]
    email = request.form["email"]
    locality = request.form["locality"]
    phone_number = request.form["phone_number"]
    start_date = request.form["start_date"]
    end_date = request.form["end_date"] or None
    emergency_contact_name = request.form["emergency_contact_name"]
    emergency_contact_phone = request.form["emergency_contact_phone"]
    health_insurance = request.form["health_insurance"]
    health_insurance_number = request.form["health_insurance_number"]
    condicion = request.form["condicion"]
    active = True if "active" in request.form else False
    profession_id = request.form["profession_id"]
    job_id = request.form["job_id"]
    if request.form["linked_user_id"] == "Ninguno":
        linked_user_id = None
    else:
        linked_user_id = request.form["linked_user_id"]

    client = current_app.storage.client
    bucket_name = "grupo39"

    uploaded_files = upload_files(client, bucket_name)

    page = 1  # Puedes establecer una página predeterminada o obtenerla de otra manera.
    per_page = 6  # Define el número de elementos por página.

    if exists_member_dni(dni):
        error = "El DNI ingresado ya existe."
        query_obj = get_members_query()
        query_obj = query_obj.paginate(page=page, per_page=per_page)
        members = query_obj.items
        return render_template(
            "member/member_admin.html",
            members=members,
            pagination=query_obj,
            error=error,
            professions=list_profession(),
            jobs=list_job(),
        )
    elif exists_member_email(email):
        error = "El email ingresado ya existe."
        query_obj = get_members_query()
        query_obj = query_obj.paginate(page=page, per_page=per_page)
        members = query_obj.items
        return render_template(
            "member/member_admin.html",
            members=members,
            pagination=query_obj,
            error=error,
            professions=list_profession(),
            jobs=list_job(),
        )
    else:

        # Crear el nuevo miembro
        create_member_in_db(
            name=name,
            surname=surname,
            dni=dni,
            email=email,
            address=address,
            locality=locality,
            phone_number=phone_number,
            start_date=start_date,
            end_date=end_date,
            emergency_contact_name=emergency_contact_name,
            emergency_contact_phone=emergency_contact_phone,
            health_insurance=health_insurance,
            health_insurance_number=health_insurance_number,
            condicion=condicion,
            active=active,
            profession_id=profession_id,
            job_id=job_id,
            cv=uploaded_files.get("cv"),
            copy_dni=uploaded_files.get("copy_dni"),
            degree=uploaded_files.get("degree"),
            linked_user_id=linked_user_id,
        )
        flash("Miembro creado con éxito.", "success")
        # Redirigir a la página de administración de miembros
        return redirect(url_for("members.member_admin"))


@bp.route(
    "/members/update_member", methods=["POST"]
)  ##GUARDA ACA ESTE MEMBERS HAY QUE PREGUNTAR
def update_member():
    """
    Edita un miembro existente en la base de datos.

    Captura los datos del formulario, actualiza los datos del miembro y guarda los cambios.

    Args:
        Ninguno.

    Returns:
        Response: Redirige al menú de miembros tras actualizar el miembro.
    """
    if not validate.validate_member_form(request.form):
        return redirect(url_for("members.member_admin"))
    dni = request.form.get("dni")
    member = Member.query.filter_by(dni=dni).first()

    if member:  # Verifica que el miembro existe
        # Obtiene los valores del formulario
        name = request.form.get("name")
        surname = request.form.get("surname")
        dni = request.form.get("dni")
        email = request.form.get("email")
        address = request.form.get("address")
        phone_number = request.form.get("phone_number")
        locality = request.form.get("locality")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date") or None
        emergency_contact_name = request.form.get("emergency_contact_name")
        emergency_contact_phone = request.form.get("emergency_contact_phone")
        health_insurance = request.form.get("health_insurance")
        health_insurance_number = request.form.get("health_insurance_number")
        condicion = request.form.get("condicion")
        active = "active" in request.form
        profession_id = int(request.form.get("profession_id"))
        job_id = int(request.form.get("job_id"))
        linked_user_id = request.form.get("linked_user_id")

        if linked_user_id == "Ninguno":
            linked_user_id = None

        client = current_app.storage.client
        bucket_name = "grupo39"

        uploaded_files = upload_files(client, bucket_name)

        # Actualiza los atributos del miembro
        member.name = name
        member.surname = surname
        member.dni = dni
        member.email = email
        member.address = address
        member.phone_number = phone_number
        member.locality = locality
        member.start_date = start_date
        member.end_date = end_date
        member.emergency_contact_name = emergency_contact_name
        member.emergency_contact_phone = emergency_contact_phone
        member.health_insurance = health_insurance
        member.health_insurance_number = health_insurance_number
        member.condicion = condicion
        member.active = active
        member.profession_id = profession_id
        member.job_id = job_id
        member.cv = uploaded_files.get("cv")
        member.copy_dni = uploaded_files.get("copy_dni")
        member.degree = uploaded_files.get("degree")
        member.linked_user_id = linked_user_id

        # Guarda los cambios
        db.session.commit()
    return redirect(url_for("members.member_admin"))


@bp.route("/members/view/<int:member_id>", methods=["GET"])
def view_member(member_id):
    member = Member.query.get(member_id)
    return render_template("member/view_member.html", member=member)
