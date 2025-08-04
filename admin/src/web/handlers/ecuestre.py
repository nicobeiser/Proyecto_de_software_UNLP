from src.web.handlers import auth as authoritation
from src.web.core.auth import role
from src.web.core import auth

def has_permission(session, permission_name):
    """
    Verifica si el usuario tiene el permiso con el nombre permission_name.
    args:
        session: dict: La sesión del usuario.
        permission_name: str: El nombre del permiso.
    return:
        bool: True si el usuario tiene el permiso, False si no.
    """
    if not authoritation.is_logged(session):
        return False
    
    id = session.get("user_id")
    if not id:
        return False
    
    user = auth.get_user_by_id(id)
    if not user:
        return False
   
    for role in user.roles:
        for permissions in role.permissions:
            if permissions.name == permission_name:
                return True
    
    return False

def can_show_ecuestre(session):
    """
    verifica si el usuario tiene permiso para ver la vista de ecuestre
    args:
        session: dict: La sesión del usuario.
    return:
        bool: True si el usuario tiene el permiso, False si no.
    """
    return has_permission(session, "ecuestre_show")

def can_index_ecuestre(session):
    """
    verifica si el usuario tiene permiso para ver la vista de index de ecuestre
    args:
        session: dict: La sesión del usuario.
    return:
        bool: True si el usuario tiene el permiso, False si no.
    """
    return has_permission(session, "ecuestre_index")

def can_new_ecuestre(session):
    """
    verifica si el usuario tiene permiso para ver la vista de new de ecuestre
    args:
        session: dict: La sesión del usuario.
    return:
        bool: True si el usuario tiene el permiso, False si no.
    """
    return has_permission(session, "ecuestre_new")

def can_destroy_ecuestre(session):
    """
    verifica si el usuario tiene permiso para ver la vista de destroy de ecuestre
    args:
        session: dict: La sesión del usuario.
    return:
        bool: True si el usuario tiene el permiso, False si no.
    """
    return has_permission(session, "ecuestre_destroy")

def can_update_ecuestre(session):
    """
    verifica si el usuario tiene permiso para ver la vista de update de ecuestre
    args:
        session: dict: La sesión del usuario.
    return:
        bool: True si el usuario tiene el permiso, False si no.
    """
    return has_permission(session, "ecuestre_update")