from sqlalchemy import asc, desc
from src.web.core.database import db
from src.web.core.members.member import Member
from src.web.core.rider_payment.payment import Payment_rider as Payment


def get_payments(filters, limit,page):
    """
    Obtiene los pagos realizados.
    Args:
        filters (dict): filtros de búsqueda.
    Returns:
        Pagination: pagos paginados.
    """
    query = Payment.query    
    
    start_date = filters.get("start_date")
    end_date = filters.get("end_date")
    payment_method = filters.get("payment_method")
    receiver_name = filters.get("receiver_name")
    receiver_surname = filters.get("receiver_surname")

    if start_date and end_date:
        query = query.filter(Payment.payment_date.between(start_date, end_date))
    if payment_method:
        query = query.filter_by(payment_method=payment_method)
    if receiver_name and receiver_surname:
        query = query.join(Member).filter(
            Member.name.ilike(f"%{receiver_name}%"),
            Member.surname.ilike(f"%{receiver_surname}%"),
        )
    elif receiver_surname:
        query = query.join(Member).filter(Member.surname.ilike(f"%{receiver_surname}%"))
    elif receiver_name:
        query = query.join(Member).filter(Member.name.ilike(f"%{receiver_name}%"))

    order = filters.get("order")
    if order == "desc":
        query = query.order_by(Payment.payment_date.desc())
    else:
        query = query.order_by(Payment.payment_date.desc())

    return query.paginate(page=page, per_page=limit)

def list_payment_with_debt():
    """
    Lista los pagos con deudas (is_debt=True) ordenados por fecha de pago.

    Returns:
        List[Payment]: Lista de pagos con deuda ordenados por fecha de pago.
    """
    return Payment.query.filter_by(is_debt=True).order_by(Payment.payment_date).limit(10).all()

def list_payment_with_debt_all():
    """
    Lista todos los pagos con deudas (is_debt=True) ordenados por fecha de pago.

    Returns:
        List[Payment]: Lista de pagos con deuda ordenados por fecha de pago.
    """
    return Payment.query.filter_by(is_debt=True).order_by(Payment.payment_date).all()

def get_payment_by_id(payment_id):
    """
    Obtiene un pago por su ID.
    Args:
        payment_id (int): ID del pago.
    Returns:
        Payment: pago.
    """
    return Payment.query.get(payment_id)


def create_payment(data):
    """
    Crea un nuevo pago.
    Args:
        data (dict): datos del pago.
    """
    payment = Payment(**data)
    db.session.add(payment)
    db.session.commit()


def update_payment(payment_id, data):
    """
    Actualiza un pago existente.
    Args:
        payment_id (int): ID del pago.
        data (dict): datos a actualizar
    """
    payment = Payment.query.get(payment_id)
    for key, value in data.items():
        setattr(payment, key, value)
    db.session.commit()


def delete_payment(payment_id):
    """
    Elimina un pago.
    Args:
        payment_id (int): ID del pago.
    """
    payment = Payment.query.get(payment_id)
    db.session.delete(payment)
    db.session.commit()
