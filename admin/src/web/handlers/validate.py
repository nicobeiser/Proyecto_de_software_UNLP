from flask import flash
from datetime import datetime
from src.web.core import rider as rider_module
from src.web.core import members as members_module
from src.web.core import ecuestre as horse_module

from src.web.core import members
from src.web.core import auth


# Validadores genéricos
def validate_is_int(value):
    """
    Valida que un valor sea un número entero.

    args:
        value (str): El valor a validar.

    return:
        bool: True si el valor es un número entero, False en caso contrario.
    """
    try:
        int(value)
    except ValueError:
        return False
    return True


def validate_string(value):
    """
    Valida que una cadena de texto no exceda los 250 caracteres.

    args:
        str: La cadena de texto a validar.
    return:
        bool: True si la cadena es válida, False si excede los 250 caracteres.
    """
    if len(value) > 250:
        return False
    return True


def validate_role(roles):
    """
    Valida que un rol sea uno de los roles permitidos.

    args:
        roles (list): La lista de roles a validar.

    return:
        bool: True si todos los roles son válidos, False si alguno de los roles no es válido.
    """
    for role in roles:
        if role is None or not role.isdigit() or int(role) <= 0:
            return False
        if auth.get_role_by_id(int(role)) is None:
            return False
    return True


def validate_member(member_id):
    """
    Valida que un ID de miembro sea válido.

    args:
        member_ids (list): La lista de IDs de miembros a validar.

    return:
        bool: True si todos los IDs de miembros son válidos, False si alguno de los IDs no es válido.
    """
    if member_id is None or not member_id.isdigit() or int(member_id) <= 0:
        return False
    if members.get_member_by_id(int(member_id)) is None:
        return False
    return True


def validate_birth_date(birth_date):
    """
    Valida que una fecha de nacimiento no sea en el futuro.

    args:
        birth_date (str): La fecha de nacimiento en formato YYYY-MM-DD.

    return:
        bool: True si la fecha es válida, False si es en el futuro.
    """
    try:
        birth_date_obj = datetime.strptime(birth_date, "%Y-%m-%d")
    except ValueError:
        flash("La fecha de entrada no es válida.", "danger")
        return False
    if birth_date_obj > datetime.now():
        return False
    return True


def validate_age(age):
    """
    Valida que una edad sea un número positivo.

    args:
        age (str): La edad a validar.

    return:
        bool: True si la edad es válida, False si no es un número positivo.
    """
    try:
        age = int(age)
        if age <= 0:
            return False
    except ValueError:
        return False
    return True


def validate_percentage(percentage):
    """
    Valida que un porcentaje sea un número entre 0 y 100.

    args:
        percentage (str): El porcentaje a validar.

    return:
        bool: True si el porcentaje es válido, False si no es un número entre 0 y 100.
    """
    try:
        percentage = int(percentage)
        if not (0 <= percentage <= 100):
            return False
    except (TypeError, ValueError):
        return False
    return True


def validate_type_jya(type_jya):
    """
    Valida que el tipo de jinete/amazona sea uno de los tipos permitidos.

    args:
        type_jya (str): El tipo de jinete/amazona a validar.

    return:
        bool: True si el tipo es válido, False si no es un tipo permitido.
    """
    allowed_types = [
        "hipoterapia",
        "monta_terapeutica",
        "deporte_ecuestre_adaptado",
        "actividades_recreativas",
        "equitacion",
    ]

    if type_jya not in allowed_types:
        return False
    return True


def validate_age_birth_date_consistency(age, birth_date):
    """
    Valida que la edad sea coherente con la fecha de nacimiento.

    args:
        age (str): La edad a validar.
        birth_date (str): La fecha de nacimiento en formato YYYY-MM-DD.

    return:
        bool: True si la edad es coherente con la fecha de nacimiento, False si no lo es.
    """
    try:
        birth_date_obj = datetime.strptime(birth_date, "%Y-%m-%d")
    except ValueError:
        flash("La fecha de entrada no es válida.", "danger")
        return False
    age_diff = datetime.now().year - birth_date_obj.year
    if age_diff != age:
        return False
    return True


def validate_profession(profession_id):
    """
    Valida que un ID de profesión sea válido.

    args:
        profession_id (str): El ID de profesión a validar.

    return:
        bool: True si el ID de profesión es válido, False si no es un número positivo.
    """
    try:
        profession_id = int(profession_id)
        if profession_id <= 0:
            return False
        if not members.get_profession_by_id(profession_id):
            return False
    except ValueError:
        return False
    return True


def validate_entry_date(entry_date):
    """
    Valida que una fecha de entrada no sea en el futuro.

    args:
        entry_date (str): La fecha de entrada en formato YYYY-MM-DD.

    return:
        bool: True si la fecha es válida, False si es en el futuro.
    """
    try:
        entry_date_obj = datetime.strptime(entry_date, "%Y-%m-%d")
    except ValueError:
        flash("La fecha de entrada no es válida.", "danger")
        return False
    if entry_date_obj > datetime.now():
        return False
    return True


def validate_breed(breed):
    """
    Valida que la raza sea una cadena de texto válida.

    args:
        breed (str): La raza a validar.

    return:
        bool: True si la raza es válida, False en caso contrario.
    """
    if not breed.isalpha():
        return False
    return True


def validate_fur(fur):
    """
    Valida que el pelaje sea una cadena de texto válida.

    args:
        fur (str): El pelaje a validar.

    return:
        bool: True si el pelaje es válido, False en caso contrario.
    """
    if not fur.isalpha():
        return False
    return True


def validate_status(status):
    """
    Valida que el estado sea 'alquilado' o 'comprado'.

    args:
        status (str): El estado a validar.

    return:
        bool: True si el estado es válido, False en caso contrario.
    """
    allowed_statuses = ["alquilado", "comprado"]
    if status.lower() not in allowed_statuses:
        return False
    return True


def validate_contition(condition):
    """
    Valida que la condición sea 'regular' o 'de baja'.

    args:
        condition (str): La condición a validar.

    return:
        bool: True si la condición es válida, False en caso contrario.
    """
    allowed_conditions = ["voluntario", "Personal Rentado"]
    if condition.lower() not in allowed_conditions:
        return False
    return True


def validate_user(user_id):
    """
    Valida que un ID de usuario sea válido.

    args:
        user_id (str): El ID de usuario a validar.

    return:
        bool: True si el ID de usuario es válido, False si no es un número positivo.
    """
    try:
        user_id = int(user_id)
        if user_id <= 0:
            return False
        if not auth.get_user_by_id(user_id):
            return False
    except ValueError:
        return False
    return True


def validate_gender(gender):
    """
    Valida que el género sea 'macho' o 'hembra'.

    args:
        gender (str): El género a validar.

    return:
        bool: True si el género es válido, False en caso contrario.
    """
    allowed_genders = ["macho", "hembra"]
    if gender.lower() not in allowed_genders:
        return False
    return True


def validate_id(id):
    """
    Valida que un ID sea un número positivo.

    args:
        id (str): El ID a validar.

    return:
        bool: True si el ID es válido, False si no es un número positivo.
    """
    try:
        id = int(id)
        if id <= 0:
            return False
    except ValueError:
        return False
    return True


def validate_job(job_id):
    """
    Valida que un ID de trabajo sea válido.

    args:
        job_id (str): El ID de trabajo a validar.

    return:
        bool: True si el ID de trabajo es válido, False si no es un número positivo.
    """
    try:
        job_id = int(job_id)
        if job_id <= 0:
            return False
        if not members.get_job_by_id(job_id):
            return False
    except ValueError:
        return False
    return True


def validate_name(name):
    """
    Valida que el nombre de un usuario sea válido.

    Args:
        name (str): El nombre a validar.

    Returns:
        bool: True si el nombre es válido, False si no lo es.
    """
    name = name.replace(" ", "")
    if not name.isalpha():
        return False
    return True


def validate_alphanumeric_string(value):
    """
    Valida que un valor sea alfanumérico.

    Args:
        value (str): El valor a validar.

    Returns:
        bool: True si el valor es alfanumérico, False si no lo es.
    """
    value = value.replace(" ", "")
    if not value.isalnum():
        return False
    return True


def validate_horse_form(params):
    """
    Valida los campos de texto de un formulario de caballo.

    args:
        form (dict): El formulario que contiene los campos de texto.

    return:
        bool: True si todos los campos de texto son válidos, False si algún campo es inválido.
    """
    required_fields_string = [
        "name",
        "gender",
        "breed",
        "fur",
        "status",
        "asigned_seat",
        "trainer",
        "raider",
        "type_jya",
    ]
    required_fields_dates = ["birth_date", "entry_date"]
    for field in required_fields_string:
        if not params.get(field):
            flash(f"El campo {field} es obligatorio.", "danger")
            return False
        if not validate_string(params.get(field)):
            flash(f"El campo {field} es demasiado largo.", "danger")
            return False

    for field in required_fields_dates:
        if not params.get(field):
            flash(f"El campo {field} es obligatorio.", "danger")
            return False
        if not validate_birth_date(params.get(field)):
            if field == "birth_date":
                flash(f"La fecha de nacimiento no puede ser en el futuro.", "danger")
            else:
                flash(f"La fecha de ingreso no puede ser en el futuro.", "danger")
            return False

    if not validate_member(params.get("trainer")):
        flash("El entrenador seleccionado no es válido.", "danger")
        return False
    if not validate_member(params.get("raider")):
        flash("El jinete seleccionado no es válido.", "danger")
        return False
    if not validate_breed(params.get("breed")):
        flash("La raza debe contener solo letras.", "danger")
        return False
    if not validate_fur(params.get("fur")):
        flash("El pelaje debe contener solo letras.", "danger")
        return False
    if not validate_status(params.get("status")):
        flash("El estado seleccionado no es válido.", "danger")
        return False
    if not validate_gender(params.get("gender")):
        flash("El género seleccionado no es válido.", "danger")
        return False
    if not validate_name(params.get("name")):
        flash("El nombre debe contener solo letras.", "danger")
        return False

    return True


# Validadores usuarios
def validate_user_edit_form(params):
    """
    Verifica que los parámetros para registrar un usuario sean correctos.

    args:
        params (dict): parámetros del formulario.

    return:
        bool: True si los parámetros son válidos, False en caso contrario.
    """
    required_fields = ["name", "email"]

    for field in required_fields:
        if not params.get(field):
            flash(f"El campo {field} es obligatorio.", "danger")
            return False
        if not validate_string(params.get(field)):
            flash(f"El campo {field} es demasiado largo.", "danger")
            return False
    if not validate_name(params.get("name")):
        flash("El alias debe contener solo letras.", "danger")
        return False
    if not validate_email(params.get("email")):
        flash("El correo electrónico no es válido.", "danger")
        return False

    return True


def validate_user_form(params):
    """
    Verifica que los parámetros para registrar un usuario sean correctos.

    args:
        params (dict): parámetros del formulario.

    return:
        bool: True si los parámetros son válidos, False en caso contrario.
    """
    required_fields = ["alias", "email", "password", "roles"]

    for field in required_fields:
        if not params.get(field):
            flash(f"El campo {field} es obligatorio.", "danger")
            return False
        if not validate_string(params.get(field)):
            flash(f"El campo {field} es demasiado largo.", "danger")
            return False
    if not validate_name(params.get("alias")):
        flash("El alias debe contener solo letras.", "danger")
        return False
    if not validate_email(params.get("email")):
        flash("El correo electrónico no es válido.", "danger")
        return False
    if not validate_role(params.getlist("roles")):
        flash("El rol seleccionado no es válido.", "danger")
        return False
    if not validate_password(params.get("password")):
        flash("La contraseña debe tener al menos 8 caracteres.", "danger")
        return False
    if not params.getlist("roles"):
        flash("Debe seleccionar al menos un rol.", "danger")
        return False

    return True


def validate_email(email):
    """
    Verifica que el correo electrónico tenga un formato válido.

    args:
        email (str): El correo electrónico a validar.

    return:
        bool: True si el correo electrónico es válido, False en caso contrario.
    """
    import re

    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(email_regex, email) is not None


def validate_password(password):
    """
    Verifica que la contraseña tenga al menos 8 caracteres.

    args:
        password (str): La contraseña a validar.

    return:
        bool: True si la contraseña es válida, False en caso contrario.
    """
    return len(password) >= 8


# Validadores jinetes y amazonas


def validate_rider_form(params):
    """Verifica que los parámetros para registrar un jinete/amazona sean correctos.
    Args:
        params (dict): parámetros del formulario.
    Returns:
        bool: True si los parámetros son válidos, False en caso contrario.
    """

    print(params)
    required_fields = [
        "id",
        "first_name",
        "last_name",
        "age",
        "birth_date",
        "birth_location",
        "actual_residence_street",
        "actual_residence_number",
        "actual_residence_city",
        "actual_residence_province",
        "phone_number",
        "emergency_contact_name",
        "emergency_contact_phone",
    ]

    for field in required_fields:
        if not params.get(field):
            flash(f"El campo {field} es obligatorio.", "danger")
            return False

    if not validate_name(params.get("first_name")):
        flash("El nombre debe contener solo letras.", "danger")
        return False

    if not validate_name(params.get("last_name")):
        flash("El apellido debe contener solo letras.", "danger")
        return False

    if not validate_name(params.get("emergency_contact_name")):
        flash(
            "El nombre del contacto de emergencia debe contener solo letras.", "danger"
        )
        return False

    if not validate_alphanumeric_string(params.get("actual_residence_province")):
        flash("La provincia de residencia actual debe contener solo letras.", "danger")
        return False

    if not validate_alphanumeric_string(params.get("actual_residence_city")):
        flash(
            "La ciudad de residencia actual debe contener solo letras o números.",
            "danger",
        )
        return False

    if not validate_alphanumeric_string(params.get("actual_residence_street")):
        flash(
            "La calle de residencia actual debe contener solo letras o números.",
            "danger",
        )
        return False

    if not validate_age(params.get("age")):
        flash("La edad debe ser un número positivo.", "danger")
        return False

    if not validate_age_birth_date_consistency(
        params.get("age"), params.get("birth_date")
    ):
        flash("La edad no coincide con la fecha de nacimiento.", "danger")
        return False

    if params.get("has_scholarship") and not validate_percentage(
        params.get("scholarship_percentage")
    ):
        flash("El porcentaje de beca debe ser un número entre 0 y 100.", "danger")
        return False

    if not params.get("phone_number").isdigit():
        flash("El teléfono debe contener solo dígitos.")
        return False

    if not params.get("emergency_contact_phone").isdigit():
        flash("El teléfono del contacto de emergencia debe contener solo dígitos.")
        return False

    if params.get("has_disability_certificate"):
        possible_disability_types = ["Mental", "Motora", "Sensorial", "Visceral"]
        if params.get("disability_type") not in possible_disability_types:
            flash("El tipo de discapacidad no es válido.", "danger")
            return False

    return True


def validate_rider_payment_form(params):
    """Verifica que los parámetros para registrar un pago de
    jinete/amazona sean correctos.
    Args:
        params (dict): parámetros del formulario.
    Returns:
        bool: True si los parámetros son válidos, False en caso contrario.
    """
    try:
        datetime.strptime(params.get("payment_date"), "%Y-%m-%d")
    except ValueError:
        flash("La fecha de pago no es válida.", "danger")
        return False
    if datetime.strptime(params.get("payment_date"), "%Y-%m-%d") > datetime.now():
        flash("La fecha de pago no puede ser en el futuro.", "danger")
        return False

    if not params.get("amount").isdigit():
        flash("El monto debe ser un número.", "danger")
        return False

    if not members_module.get_member_by_id(params.get("received_by")):
        flash("El miembro que recibió el pago no existe.", "danger")
        return False

    if not rider_module.get_rider_by_id(params.get("rider_id")):
        flash("El jinete/amazona no existe.", "danger")
        return False
    if params.get("is_debt") not in [True, False]:
        flash("El campo deuda debe ser Verdadero o Falso.", "danger")
        return False

    if params.get("payment_method") not in [
        "Efectivo",
        "Tarjeta de Crédito",
        "Tarjeta de Débito",
    ]:
        flash("El método de pago no es válido.", "danger")
        return False
    try:
        monto = float(params.get("amount"))
    except ValueError:
        flash("El monto debe ser un número.", "danger")
        return False
    if not monto > 0:
        flash("El monto debe ser mayor a 0.", "danger")
        return False

    return True


def validate_document_form(doc_title, doc_type, format, source):
    """
    Valida los campos de texto de un formulario de documento.

    Args:
        doc_title (str): Título del documento.
        doc_type (str): Tipo de documento.
        format (str): Formato del documento (archivo o enlace).
        source (str): Fuente del documento.

    Returns:
        bool: True si todos los campos de texto son válidos, False si algún campo es inválido.
    """
    if not doc_title or len(doc_title) > 255:
        flash(
            "El título del documento es obligatorio y debe tener menos de 255 caracteres.",
            "danger",
        )
        return False

    if doc_type not in [
        "entrevista",
        "evaluacion",
        "planificaciones",
        "evolucion",
        "cronicas",
        "documental",
    ]:
        flash("El tipo de documento no es válido.", "danger")
        return False

    if format not in ["file", "link"]:
        flash("El formato del documento no es válido.", "danger")
        return False

    if format == "file" and not source:
        flash("Debe proporcionar un archivo.", "danger")
        return False

    if format == "link" and (
        not source or not source.startswith(("http://", "https://"))
    ):
        flash(
            "Debe proporcionar un enlace válido, debe incluir http:// o https://.",
            "danger",
        )
        return False

    return True


def validate_job_proposal_form(params):
    """
    Verifica que los parámetros para registrar una propuesta de trabajo institucional sean correctos.

    Args:
        params (dict): parámetros del formulario.

    Returns:
        bool: True si los parámetros son válidos, False en caso contrario.
    """
    print(params)

    if not rider_module.get_rider_by_id(params.get("rider_id")):
        flash("El ID del jinete/amazona no es válido.", "danger")
        return False

    if params.get("work_proposal") not in [
        "Hipoterapia",
        "Monta Terapéutica",
        "Deporte Ecuestre Adaptado",
        "Actividades Recreativas",
        "Equitación",
    ]:
        flash("La propuesta de trabajo no es válida.", "danger")
        return False

    if params.get("condition") not in ["REGULAR", "DE BAJA"]:
        flash("La condición no es válida.", "danger")
        return False

    if params.get("location") not in ["CASJ", "HLP", "OTRO"]:
        flash("La sede no es válida.", "danger")
        return False

    if params.get("days", []) == []:
        flash("Debe seleccionar al menos un día de trabajo.", "danger")
        return

    valid_days = [
        "Lunes",
        "Martes",
        "Miércoles",
        "Jueves",
        "Viernes",
        "Sábado",
        "Domingo",
    ]
    if not all(day in valid_days for day in params.get("days")):
        flash("Uno o más días seleccionados no son válidos.", "danger")
        return False

    if not members_module.get_member_by_id(params.get("teacher_id")):
        flash("El profesor/a o terapeuta no existe.", "danger")
        return False

    if not members_module.get_member_by_id(params.get("horse_conductor_id")):
        flash("El conductor/a del caballo no existe.", "danger")
        return False

    if not horse_module.get_horse_by_id(params.get("horse_id")):
        flash("El caballo no existe.", "danger")
        return False

    if not members_module.get_member_by_id(params.get("assistant_id")):
        flash("El auxiliar de pista no existe.", "danger")
        return False

    return True


def validate_payment_form(params):
    """
    Verifica que los parámetros para registrar un pago sean correctos.

    Args:
        params (dict): parámetros del formulario.

    Returns:
        bool: True si los parámetros son válidos, False en caso contrario.
    """
    # Validar cantidad
    try:
        amount = float(params.get("amount"))
        if amount <= 0:
            flash("La cantidad debe ser mayor a 0.", "danger")
            return False
    except (TypeError, ValueError):
        flash("La cantidad debe ser un número válido.", "danger")
        return False

    # Validar fecha de pago
    try:
        payment_date = datetime.strptime(params.get("date"), "%Y-%m-%d")
        if payment_date > datetime.now():
            flash("La fecha de pago no puede ser en el futuro.", "danger")
            return False
    except (TypeError, ValueError):
        flash("La fecha de pago no es válida.", "danger")
        return False

    # Validar descripción
    if not params.get("description"):
        flash("La descripción es obligatoria.", "danger")
        return False

    # Validar método de pago
    if params.get("method") not in ["Honorarios", "Proveedor", "Gastos Varios"]:
        flash("El método de pago no es válido.", "danger")
        return False

    # Validar beneficiario si el método de pago es "Honorarios"
    if params.get("method") == "Honorarios":
        beneficiary_dni = params.get("beneficiary")
        if not beneficiary_dni:
            flash(
                "El beneficiario es obligatorio para el método de pago 'Honorarios'.",
                "danger",
            )
            return False
        if not members.get_members_by_dni(beneficiary_dni):
            flash("El beneficiario no existe.", "danger")
            return False

    return True


def validate_member_form(params):
    """
    Verifica que los parámetros para registrar un miembro sean correctos.

    args:
        params (dict): parámetros del formulario.

    return:
        bool: True si los parámetros son válidos, False en caso contrario.
    """
    required_fields = [
        "name",
        "surname",
        "dni",
        "address",
        "email",
        "locality",
        "phone_number",
        "start_date",
        "emergency_contact_name",
        "emergency_contact_phone",
        "health_insurance",
        "health_insurance_number",
        "condicion",
    ]
    for field in required_fields:
        if not params.get(field):
            flash(f"El campo {field} es obligatorio.", "danger")
            return False
        if not validate_string(params.get(field)):
            flash(f"El campo {field} es demasiado largo.", "danger")
            return False

    if not validate_name(params.get("name")):
        flash("El nombre debe contener solo letras.", "danger")
        return False
    if not validate_name(params.get("surname")):
        flash("El apellido debe contener solo letras.", "danger")
        return False
    if not validate_alphanumeric_string(params.get("address")):
        flash("La dirección debe ser alfanumérica.", "danger")
        return False
    if not validate_email(params.get("email")):
        flash("El correo electrónico no es válido.", "danger")
        return False
    if not validate_alphanumeric_string(params.get("locality")):
        flash("La localidad debe ser alfanumerica.", "danger")
        return False
    if not validate_is_int(params.get("phone_number")):
        flash("El número de teléfono debe contener solo dígitos.", "danger")
        return False
    if not validate_job(params.get("job_id")):
        flash("El trabajo seleccionado no es válido.", "danger")
        return False
    if not validate_profession(params.get("profession_id")):
        flash("La profesión seleccionada no es válida.", "danger")
        return False
    return True


def validate_content_form(params):
    """
    Verifica que los parámetros para registrar un contenido sean correctos.

    args:
        params (dict): parámetros del formulario.

    return:
        bool: True si los parámetros son válidos, False en caso contrario.
    """
    required_fields = [
        "title",
        "body",
        "pompadour",
        "state",
    ]
    for field in required_fields:
        if not params.get(field):
            flash(f"El campo {field} es obligatorio.", "danger")
            return False
        if not field == "body" and not validate_string(params.get(field)):
            flash(f"El campo {field} es demasiado largo.", "danger")
            return False
    if params.get("state") not in ["Publicado", "Borrador", "Archivado"]:
        flash("El estado seleccionado no es válido.", "danger")
        return False
    return True


def validate_issue_data(data):
    """
    Valida los datos de un formulario de mensaje de contacto.
    args:
        data (dict): Los datos del formulario.
    return:
        bool: True si los datos son válidos, False en caso contrario.
    """
    if not ("name" in data and "email" in data and "message" in data):
        return False

    if not (
        isinstance(data["name"], str)
        and isinstance(data["email"], str)
        and isinstance(data["message"], str)
    ):
        return "Todos los campos son obligatorios."

    if len(data["name"]) == 0 or len(data["email"]) == 0 or len(data["message"]) == 0:
        return "Todos los campos son obligatorios."

    if validate_name(data["name"]) is False:
        return "El nombre no es válido."

    if not validate_email(data["email"]):
        return "El correo electrónico no es válido."

    if len(data["message"]) > 500:
        return "El mensaje es demasiado largo."

    return None
