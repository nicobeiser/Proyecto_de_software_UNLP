from src.web.core.rider_payment import list_payment_with_debt, list_payment_with_debt_all
from src.web.core.rider import get_riders_with_scholarship, get_riders_with_scholarship_limited
from src.web.core.issue import get_issues_limited, get_issues
from flask import Blueprint, render_template
from flask import send_file
import pandas as pd
import io
from flask import abort, request
from src.web.handlers import auth as authoritation



bp = Blueprint("reports", __name__, url_prefix="/reports")

@bp.route("/reports_menu", methods=["GET"])
def reports_menu():
    """
    Muestra el menú de reportes.

    Returns:
        Response: Renderiza la plantilla de menú de reportes.
    """
    if not authoritation.has_permission("reports_show"):
        return abort(401)

    payments_rider_with_debt = list_payment_with_debt()
    riders_with_scholarship = get_riders_with_scholarship_limited()
    issues = get_issues_limited()

    return render_template(
        "reports/reports_menu.html", 
        payments_rider_with_debt=payments_rider_with_debt,
        riders_with_scholarship=riders_with_scholarship,
        issues=issues
    )


@bp.route("/download_riders_with_scholarship", methods=["GET"])
def download_scholarships():
    """
    Genera un archivo Excel con todos los riders con beca.

    Args:
        Ninguno.
    
    Returns:
        Response: Archivo Excel descargable.
    """
    if not authoritation.has_permission("reports_index"):
        return abort(401)

    riders = get_riders_with_scholarship()

    data = [{
        "Nombre completo": rider.last_name + ", " + rider.first_name,
        "Dni": rider.id,
        "Edad": rider.age,
        "Numero de telefono": rider.phone_number,
        "Porcentaje de Becado": rider.scholarship_percentage
    } for rider in riders]

    df = pd.DataFrame(data)

    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name='J&A con Beca')
    output.seek(0)

    return send_file(
        output,
        as_attachment=True,
        download_name='riders_con_beca.xlsx',
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

@bp.route("/download_issues", methods=["GET"])
def download_issues():
    """
    Genera un archivo Excel con todos los issues.

    Args:
        Ninguno.
    
    Returns:
        Response: Archivo Excel descargable.
    """
    if not authoritation.has_permission("reports_index"):
        return abort(401)

    issues = get_issues()

    data = [{
        "Nombre": issue.name,
        "Email": issue.email,
        "Mensaje": issue.message,
        "Estado": issue.status,
        "Fecha de creación": issue.created_at,
    } for issue in issues]

    df = pd.DataFrame(data)

    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name='Issues')
    output.seek(0)

    return send_file(
        output,
        as_attachment=True,
        download_name='issues.xlsx',
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

@bp.route('/download-debts', methods=['GET'])
def download_debts():
    """
    Genera un archivo Excel con todos los pagos con deuda.
    
    Returns:
        Response: Archivo Excel descargable.
    """
    if not authoritation.has_permission("reports_index"):
        return abort(401)
    # Obtener todos los pagos con deuda
    payments = list_payment_with_debt_all()

    # Crear un DataFrame con los datos
    data = [{
        "Nombre completo J&A": payment.rider.last_name + ", " + payment.rider.first_name,
        "Fecha de Pago": payment.payment_date,
        "Método de Pago": payment.payment_method,
        "Monto": payment.amount
    } for payment in payments]
    
    df = pd.DataFrame(data)

    # Guardar el DataFrame en un archivo Excel en memoria
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name='Pagos con Deuda')
    output.seek(0)

    # Enviar el archivo como respuesta
    return send_file(
        output,
        as_attachment=True,
        download_name='pagos_con_deuda.xlsx',
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
