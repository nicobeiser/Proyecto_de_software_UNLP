from flask import render_template
from dataclasses import dataclass

@dataclass
class Error:
    code: int
    message: str
    description: str

def error_not_found(e):
    """
    Maneja el error 404 - Not Found.
    
    args:
        e (Exception): La excepción que causó el error.
    
    return:
        tuple: Una tupla que contiene el template renderizado y el código de estado HTTP 404.
    """
    error = Error(404, "Not Found", "The requested URL was not found on the server.")
    return render_template("error.html", error=error), 404

def error_not_allowed(e):
    """
    Maneja el error 401 - Prohibido.
    
    args:
        e (Exception): La excepción que causó el error.
    
    return:
        tuple: Una tupla que contiene el template renderizado y el código de estado HTTP 401.
    """
    error = Error(401, "Prohibido", "No tenes permiso para acceder a esta pestaña")
    return render_template("error.html", error=error), 401