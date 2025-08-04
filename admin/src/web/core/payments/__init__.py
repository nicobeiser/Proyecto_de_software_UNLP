from src.web.core.payments.payment import Payment
from src.web.core.database import db
from sqlalchemy import asc, desc
from src.web.core.members.member import Member
from src.web.core.members import get_members_query

def list_payment():                              ##index
    """
    Obtiene una lista de todos los pagos.

    Returns:
        list: Una lista de objetos Payment que representan todos los pagos en la base de datos.
    """
    return Payment.query.all()

def create_payment_in_db(**kwargs):                     ##create payment
    """
    Crea un nuevo pago en la base de datos.

    Args:
        **kwargs: Argumentos que representan los atributos del pago.

    Returns:
        Payment: El objeto Payment creado.
    """
    payment = Payment(**kwargs)
    db.session.add(payment)
    db.session.commit()
    return payment

def get_payment_by_date(date, order='asc'):
    """
    Obtiene pagos por fecha.

    Args:
        date (str): La fecha de los pagos a obtener.
        order (str): El orden de los resultados ('asc' o 'desc').

    Returns:
        list: Una lista de objetos Payment que coinciden con la fecha dada.
    """
    query = Payment.query.filter(Payment.date.like(f'{date}%'))
    if order == 'desc':
        query = query.order_by(desc(Payment.date))
    else:
        query = query.order_by(asc(Payment.date))
    return query.all()

def get_payment_by_honorarios():
    """
    Obtiene pagos cuyo método es "Honorarios".

    Returns:
        list: Una lista de objetos Payment cuyo método es "Honorarios".
    """
    return Payment.query.filter(Payment.method == "Honorarios")

def get_payment_by_proveedor():
    """
    Obtiene pagos cuyo método es "Proveedor".

    Returns:
        list: Una lista de objetos Payment cuyo método es "Proveedor".
    """
    return Payment.query.filter(Payment.method == "Proveedor")

def get_payment_by_gastosVarios():
    """
    Obtiene pagos cuyo método es "Gastos Varios".

    Returns:
        list: Una lista de objetos Payment cuyo método es "Gastos Varios".
    """
    return Payment.query.filter(Payment.method == "Gastos Varios")

def get_range_payment(date1, date2):
    """
    Obtiene pagos en un rango de fechas.

    Args:
        date1 (str): La fecha de inicio del rango.
        date2 (str): La fecha de fin del rango.

    Returns:
        list: Una lista de objetos Payment que están dentro del rango de fechas dado.
    """
    return Payment.query.filter(Payment.date.between(date1, date2)).all()

def get_payment_by_id(id):
    """
    Obtiene un pago por su ID.

    Args:
        id (int): El ID del pago.

    Returns:
        Payment: El objeto Payment con el ID dado.
    """
    return Payment.query.get(id)

def delete_payment_in_db(id):
    """
    Elimina un pago de la base de datos.

    Args:
        id (int): El ID del pago a eliminar.
    """
    payment = Payment.query.get(id)
    db.session.delete(payment)
    db.session.commit()

def update_payment_in_db(id, **kwargs):
    """
    Actualiza un pago en la base de datos.

    Args:
        id (int): El ID del pago a actualizar.
        **kwargs: Argumentos que representan los nuevos atributos del pago.
    """
    payment = Payment.query.get(id)
    for key, value in kwargs.items():
        setattr(payment, key, value)
    db.session.commit()

def get_payment_query():
    """
    Obtiene la consulta de pagos.

    Returns:
        Query: La consulta de pagos.
    """
    return Payment.query