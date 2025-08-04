from flask import (
    Blueprint,
    request,
    Response,
    make_response,
    jsonify,
    current_app as app,
)
from src.web.core import issue
from src.web.handlers import validate
import requests
from src.web.core.api.issue_helpers import validate_recaptcha

bp = Blueprint("issue_api", __name__, url_prefix="/api/messages")


@bp.route("/", methods=["POST", "OPTIONS"])
def create_issue():
    """
    Crear una nueva consulta

    parámetros:
        - nombre: name
            en: body
            descripción: El nombre del usuario
            requerido: true
            esquema:
            tipo: string
        - nombre: email
            en: body
            descripción: El correo electrónico del usuario
            requerido: true
            esquema:
            tipo: string
        - nombre: message
            en: body
            descripción: El mensaje
            requerido: true
            esquema:
            tipo: string
        - nombre: g-recaptcha-response
            en: body
            descripción: La respuesta de reCAPTCHA
            requerido: true
            esquema:
            tipo: string
    respuestas:
        201:
            descripción: El problema fue creado exitosamente
        400:
            descripción: Solicitud incorrecta
        500:
            descripción: Error interno del servidor
    """
    if request.method == "OPTIONS":
        response = make_response()
        response.headers.add("Access-Control-Allow-Origin", "*")
        response.headers.add(
            "Access-Control-Allow-Headers", "Content-Type,Authorization"
        )
        response.headers.add("Access-Control-Allow-Methods", "POST,OPTIONS")
        return response

    data = request.get_json()
    recaptcha_response = data.get("g-recaptcha-response")

    if not validate_recaptcha(recaptcha_response):
        return jsonify({"message": "Validación de reCAPTCHA fallida"}), 400

    result = validate.validate_issue_data(data)
    if not (result is None):
        return jsonify({"message": result}), 400

    try:
        issue.create_issue(data["name"], data["email"], data["message"])
        return jsonify({}), 201
    except:
        return jsonify({"message": "Ocurrió un error."}), 500
