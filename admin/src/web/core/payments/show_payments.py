from flask import Blueprint
from flask import Flask
from src.web.core.payments import Payment
from flask import render_template, request, redirect, url_for
from src.web.core.payments import get_payment_query, get_payment_by_id
from src.web.core.payments import (
    get_payment_by_honorarios,
    get_payment_by_proveedor,
    get_payment_by_gastosVarios,
    create_payment_in_db,
    delete_payment_in_db,
    update_payment_in_db,
)
from src.web.core.members import get_members_query
from src.web.core.database import db
from flask import session
from datetime import datetime
from flask import abort
from src.web.handlers import auth as authoritation
from src.web.handlers.validate import validate_payment_form

bp = Blueprint("payments", __name__, url_prefix="/payments")


@bp.route("/payment_menu", methods=["GET"])
def payment_menu():
    """
    Muestra el menú de pagos con opciones de búsqueda, ordenamiento y paginación.

    Captura las fechas del formulario y valida que la fecha de inicio no sea mayor que la fecha de fin.
    Aplica filtros de búsqueda y ordenamiento según los parámetros recibidos.

    Args:
        Ninguno.

    Returns:
        str: Renderiza la plantilla 'payment_menu.html' con la lista de pagos, métodos de búsqueda y ordenamiento,
        miembros y mensajes de error si corresponde.
    """

    if not authoritation.has_permission("payments_show"):
        return abort(401)

    page = request.args.get("page", 1, type=int)
    per_page = 6
    search_method = request.args.get("search_method", None)
    order_method = request.args.get("order_method", "date_asc")

    # Capturar las fechas del formulario
    start_date = request.args.get("start_date", None)
    end_date = request.args.get("end_date", None)
    error_message = None

    # Validar que start_date no sea mayor que end_date
    if start_date and end_date:
        try:
            # Convertir las fechas a objetos datetime para comparar
            start_date_obj = datetime.strptime(start_date, "%Y-%m-%d")
            end_date_obj = datetime.strptime(end_date, "%Y-%m-%d")
            if start_date_obj > end_date_obj:
                error_message = (
                    "La fecha de inicio no puede ser mayor que la fecha de fin."
                )
        except ValueError:
            error_message = "Formato de fecha inválido."

    members = get_members_query()

    # Inicializar la consulta
    query_obj = get_payment_query()

    # Filtrar según el método de búsqueda
    if search_method == "Honorarios":
        query_obj = get_payment_by_honorarios()
    elif search_method == "Proveedor":
        query_obj = get_payment_by_proveedor()
    elif search_method == "Gastos Varios":
        query_obj = get_payment_by_gastosVarios()

    if order_method == "date_asc":
        query_obj = query_obj.order_by(Payment.date.asc())
    elif order_method == "date_desc":
        query_obj = query_obj.order_by(Payment.date.desc())

    if start_date and end_date and not error_message:
        query_obj = query_obj.filter(Payment.date.between(start_date, end_date))

    # Paginación
    query_obj = query_obj.paginate(page=page, per_page=per_page)
    payments = query_obj.items

    return render_template(
        "payment/payment_menu.html",
        payments=payments,
        pagination=query_obj,
        search_method=search_method,
        order_method=order_method,
        members=members,
        error_message=error_message,
    )


@bp.route("/delete_payment/<int:id>", methods=["POST"])
def delete_payment(id):
    """
    Elimina un pago de la base de datos.

    Args:
        id (int): El ID del pago a eliminar.

    Returns:
        Response: Redirige al menú de pagos.
    """

    if not authoritation.has_permission("payments_destroy"):
        return abort(401)

    delete_payment_in_db(id)
    return redirect(url_for("payments.payment_menu"))


@bp.route("/create_payment", methods=["POST"])
def create_payment():
    """
    Crea un nuevo pago en la base de datos.

    Captura los datos del formulario de creación de pagos y los envía a la base de datos.

    Args:
        Ninguno.

    Returns:
        Response: Redirige al menú de pagos tras crear el nuevo pago.
    """

    if not authoritation.has_permission("payments_new"):
        return abort(401)

    amount = request.form["amount"]
    date = request.form["date"]
    method = request.form["method"]
    description = request.form["description"]
    beneficiary = request.form["beneficiary"] if request.form["beneficiary"] else None
    params = {
        "amount": amount,
        "date": date,
        "method": method,
        "description": description,
        "beneficiary": beneficiary,
    }

    if not validate_payment_form(params):
        return redirect(url_for("payments.payment_menu"))

    create_payment_in_db(
        amount=amount,
        date=date,
        method=method,
        description=description,
        beneficiary=beneficiary,
    )
    return redirect(url_for("payments.payment_menu"))


@bp.route("/edit_payment", methods=["POST"])
def edit_payment():
    """
    Edita un pago existente en la base de datos.

    Captura los datos del formulario de edición de pagos, actualiza el pago correspondiente y guarda los cambios en la base de datos.

    Args:
        Ninguno.

    Returns:
        Response: Redirige al menú de pagos tras actualizar el pago.
    """

    if not authoritation.has_permission("payments_update"):
        return abort(401)

    id = request.form.get("payment_id")
    payment = get_payment_by_id(id)

    # Lógica para actualizar el pago
    amount = request.form.get("amount")
    date = request.form.get("date")
    method = request.form.get("method")
    description = request.form.get("description")
    beneficiary = (
        request.form.get("beneficiary") if request.form.get("beneficiary") else None
    )

    params = {
        "amount": amount,
        "date": date,
        "method": method,
        "description": description,
        "beneficiary": beneficiary,
    }

    if not validate_payment_form(params):
        return redirect(url_for("payments.payment_menu"))

    payment.amount = amount
    payment.date = date
    payment.method = method
    payment.description = description
    payment.beneficiary = beneficiary

    db.session.commit()

    return redirect(url_for("payments.payment_menu"))
