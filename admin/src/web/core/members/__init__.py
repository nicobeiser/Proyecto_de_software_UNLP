from src.web.core.members.member import Member
from src.web.core.members.job import Job
from src.web.core.members.profession import Profession
from src.web.core.database import db
from sqlalchemy import asc, desc

def list_member():
    """
    Obtiene una lista de todos los miembros.

    Returns:
        list: Una lista de objetos Member que representan todos los miembros en la base de datos.
    """
    return Member.query.all()
def get_profession_by_id(id):
    """
    Obtiene una profesión por su ID.

    Args:
        id (int): El ID de la profesión.

    Returns:
        Profession: El objeto Profession con el ID dado.
    """
    return Profession.query.filter_by(id=id).first()
def get_job_by_id(id):
    """
    Obtiene un trabajo por su ID.

    Args:
        id (int): El ID del trabajo.

    Returns:
        Job: El objeto Job con el ID dado.
    """
    return Job.query.filter_by(id=id).first()
def get_all_members():
    """
    Obtiene una lista de todos los miembros.

    Returns:
        list: Una lista de objetos Member que representan todos los miembros en la base de datos.
    """
    return Member.query.all()

def list_profession():
    """
    Obtiene una lista de todas las profesiones.

    Returns:
        list: Una lista de objetos Profession que representan todas las profesiones en la base de datos.
    """
    return Profession.query.all()

def list_job():
    """
    Obtiene una lista de todos los trabajos.

    Returns:
        list: Una lista de objetos Job que representan todos los trabajos en la base de datos.
    """
    return Job.query.all()

def create_member(**kwargs):
    """
    Crea un nuevo miembro en la base de datos.

    Args:
        **kwargs: Argumentos que representan los atributos del miembro.

    Returns:
        Member: El objeto Member creado.
    """
    member = Member(**kwargs)
    db.session.add(member)
    db.session.commit()
    return member

def create_job(**kwargs):
    """
    Crea un nuevo trabajo en la base de datos.

    Args:
        **kwargs: Argumentos que representan los atributos del trabajo.

    Returns:
        Job: El objeto Job creado.
    """
    job = Job(**kwargs)
    db.session.add(job)
    db.session.commit()
    return job

def create_profession(**kwargs):
    """
    Crea una nueva profesión en la base de datos.

    Args:
        **kwargs: Argumentos que representan los atributos de la profesión.

    Returns:
        Profession: El objeto Profession creado.
    """
    profession = Profession(**kwargs)
    db.session.add(profession)
    db.session.commit()
    return profession

def assign_job(member, job):
    """
    Asigna un trabajo a un miembro.

    Args:
        member (Member): El miembro al que se le asignará el trabajo.
        job (Job): El trabajo a asignar.

    Returns:
        Member: El objeto Member actualizado.
    """
    member.job = job
    db.session.add(member)
    db.session.commit()
    return member

def assign_profession(member, profession):
    """
    Asigna una profesión a un miembro.

    Args:
        member (Member): El miembro al que se le asignará la profesión.
        profession (Profession): La profesión a asignar.

    Returns:
        Member: El objeto Member actualizado.
    """
    member.profession = profession
    db.session.add(member)
    db.session.commit()
    return member

def get_members_by_name(name):
    """
    Obtiene miembros por nombre.

    Args:
        name (str): El nombre de los miembros a obtener.


    Returns:
        list: Una lista de objetos Member que coinciden con el nombre dado.
    """
    query = Member.query.filter(Member.name.ilike(f"{name}%"))

    return query

def get_members_by_surname(surname):
    """
    Obtiene miembros por apellido.

    Args:
        surname (str): El apellido de los miembros a obtener.

    Returns:
        list: Una lista de objetos Member que coinciden con el apellido dado.
    """
    query = Member.query.filter(Member.surname.ilike(f"{surname}%"))

    return query

def get_members_by_dni(dni):
    """
    Obtiene miembros por DNI.

    Args:
        dni (str): El DNI de los miembros a obtener.

    Returns:
        list: Una lista de objetos Member que coinciden con el DNI dado.
    """
    query = Member.query.filter(Member.dni.ilike(f'{dni}%'))


    return query

def get_members_by_email(email):
    """
    Obtiene miembros por correo electrónico.

    Args:
        email (str): El correo electrónico de los miembros a obtener..

    Returns:
        list: Una lista de objetos Member que coinciden con el correo electrónico dado.
    """
    query = Member.query.filter(Member.email.ilike(f"{email}%"))
    return query

def get_members_by_date(start_date):
    """
    Obtiene miembros por fecha de inicio.

    Args:
        start_date (str): La fecha de inicio de los miembros a obtener..

    Returns:
        list: Una lista de objetos Member que coinciden con la fecha de inicio dada.
    """
    query = Member.query.filter(Member.start_date.like(f"{start_date}%"))

    return query

def delete_member(id):
    """
    Elimina un miembro de la base de datos.

    Args:
        id (int): El ID del miembro a eliminar.
    """
    member = get_member_by_id(id)
    if member:
        db.session.delete(member)
        db.session.commit()
        print("se ha eliminado un usuario con exito")
    else:
        print("no se ha encontrado el usuario")

def get_member_by_id(id):
    """
    Obtiene un miembro por su ID.

    Args:
        id (int): El ID del miembro.

    Returns:
        Member: El objeto Member con el ID dado.
    """
    return Member.query.filter_by(id=id).first()

def get_members(page, per_page):
    """
    Obtiene miembros con paginación.

    Args:
        page (int): El número de página.
        per_page (int): El número de miembros por página.

    Returns:
        Pagination: Un objeto de paginación con los miembros.
    """
    return Member.query.paginate(page=page, per_page=per_page)

def get_members_query():
    """
    Obtiene la consulta de miembros.

    Returns:
        Query: La consulta de miembros.
    """
    return Member.query

def get_member_by_dni(dni):
    """
    Obtiene un miembro por su DNI.

    Args:
        dni (str): El DNI del miembro.

    Returns:
        Member: El objeto Member con el DNI dado.
    """
    return Member.query.filter_by(dni=dni).first()

def update_member(dni, **kwargs):
    """
    Actualiza un miembro en la base de datos.

    Args:
        dni (str): El DNI del miembro a actualizar.
        **kwargs: Argumentos que representan los nuevos atributos del miembro.
    """
    member = get_member_by_dni(dni)
    if member:
        for key, value in kwargs.items():
            setattr(member, key, value)
        db.session.commit()

def exists_member_dni(dni):
    """
    Verifica si existe un miembro con el DNI dado.

    Args:
        dni (str): El DNI a verificar.

    Returns:
        bool: True si existe un miembro con el DNI dado, False en caso contrario.
    """
    return Member.query.filter_by(dni=dni).first() is not None

def exists_member_email(email):
    """
    Verifica si existe un miembro con el correo electrónico dado.

    Args:
        email (str): El correo electrónico a verificar.

    Returns:
        bool: True si existe un miembro con el correo electrónico dado, False en caso contrario.
    """
    return Member.query.filter_by(email=email).first() is not None
