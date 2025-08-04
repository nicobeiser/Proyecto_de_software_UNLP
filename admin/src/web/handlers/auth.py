from src.web.core import auth
from flask import session


def is_logged(session):
    """
    Verifica si el usuario está logueado.

    args:
        session (dict): La sesión actual del usuario.

    return:
        bool: True si el usuario está logueado, False en caso contrario.
    """
    user = auth.get_user_by_id(session.get("user_id"))
    if  user and user.active:
        return True
    return False

def is_admin(session):
    """
    Verifica si el usuario tiene el rol de administrador del sistema.

    args:
        session (dict): La sesión actual del usuario.

    return:
        bool: True si el usuario es administrador del sistema, False en caso contrario.
    """
    if not is_logged(session):
        return False
    for role in session.get("roles"):
        if role == "System Admin":
            return True
    return False


def is_ecuestre(session):
    """
    Verifica si el usuario tiene el rol de ecuestre o es administrador del sistema.

    args:
        session (dict): La sesión actual del usuario.

    return:
        bool: True si el usuario es ecuestre o administrador del sistema, False en caso contrario.
    """
    if not is_logged(session):
        return False

    for role in session.get("roles"):
        if role == "Ecuestre":
            return True

    if is_admin(session):
        return True
    return False


def this_id_is_admin(user_id):
    """
    Verifica si el usuario con el ID dado tiene el rol de administrador del sistema.

    args:
        user_id (int): El ID del usuario.

    return:
        bool: True si el usuario es administrador del sistema, False en caso contrario.
    """
    user = auth.get_user_by_id(user_id)
    for role in user.roles:
        if role.name == "System Admin":
            return True
    return False


def has_permission(permission_name):
    """
    verifica si el usuario tiene el permiso dado.
    args:
        permission_name (str): El nombre del permiso a verificar.
    return:
        bool: True si el usuario tiene el permiso, False en caso contrario.
    """
    
    user_id = session.get("user_id")
    if not user_id:
        return False

    if not is_logged(session):
        return False
    
    if this_id_is_admin(user_id):
        return True

    user = auth.get_user_by_id(user_id)
    for role in user.roles:
        for permission in role.permissions:
            print(permission.name)
            if permission.name == permission_name:
                return True
    return False
