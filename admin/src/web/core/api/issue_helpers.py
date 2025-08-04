from flask import current_app as app
import requests


def validate_recaptcha(recaptcha_response):
    """
    Validar la respuesta de reCAPTCHA

    parámetros:
        - nombre: recaptcha_response
            descripción: La respuesta de reCAPTCHA
    respuestas:
        True:
            descripción: La respuesta de reCAPTCHA es válida
        False:
            descripción: La respuesta de reCAPTCHA es inválida
    """
    secret = app.config.get("GCAPTCHA_SECRET_KEY")
    verify_response = requests.post(
        "https://www.google.com/recaptcha/api/siteverify",
        {"secret": secret, "response": recaptcha_response},
    )
    result = verify_response.json()
    return result.get("success", False)
