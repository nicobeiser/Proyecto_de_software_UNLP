from src.web.core.database import db
from src.web.core.content.content import Content


def list_content():
    """
    Obtiene una lista de contenidos.

    Args:
        Ninguno.

    Returns:
        list: Lista de contenidos.
    """
    return Content.query.all()


def create_content(**kwargs):
    """
    Crea un nuevo contenido en la base de datos.

    Args:
        **kwargs: Argumentos clave-valor que representan los atributos del contenido.

    Returns:
        Content: El contenido creado.
    """
    content = Content(**kwargs)
    db.session.add(content)
    db.session.commit()
    return content


def get_all_content():
    """
    Se obtienen todos los contenidos

    return
        content: todos los contenidos almacenados en la base de datos
    """
    return Content.query.all()


def get_content_by_id(content_id):
    """
    Obtiene un contenido por su ID.

    Args:
        content_id (int): El ID del contenido a obtener.

    Returns:
        Content: El contenido con el ID especificado, o None si no se encuentra.
    """
    return Content.query.get(content_id)


def get_contents_query():
    """
    Obtiene una consulta para todos los contenidos.

    Returns:
        BaseQuery: Una consulta para obtener todos los contenidos.
    """
    return Content.query


def delete_content_by_id(content_id):
    """
    Elimina un contenido por su ID.

    Args:
        content_id (int): El ID del contenido a eliminar.

    Returns:
        Content: El contenido eliminado.
    """
    content = Content.query.get(content_id)
    db.session.delete(content)
    db.session.commit()
    return content


def update_content(content):
    """
    Guarda los cambios realizados en un contenido.

    Args:
        content (Content): El contenido con los cambios a guardar.

    Returns:
        Content: El contenido con los cambios guardados.
    """
    db.session.add(content)
    db.session.commit()
    return content
