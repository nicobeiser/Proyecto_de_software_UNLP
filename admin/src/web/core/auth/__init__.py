from src.web.core.auth.user import User
from src.web.core.auth.role import Role
from src.web.core.auth.permission import Permission, Role_permissions
from src.web.core.database import db
from src.web.core.auth.bcrypt import bcrypt
from datetime import datetime


def list_user():
    return User.query.all()


def create_user(**kwargs):
    """
    Crea un usuario en la base de datos
    """

    user = User(**kwargs)
    db.session.add(user)
    db.session.commit()
    return user


def delete_user_by_mail(email):
    """
    elimina un usuario de la base de datos
    """
    user = get_user_by_email(email)
    if user:
        db.session.delete(user)
        db.session.commit()
        print("Usuario eliminado")
    else:
        print("Usuario no encontrado")

def get_user_by_alias(alias):
    return User.query.filter_by(name=alias).first()

def get_user_contains_alias(alias):
    return User.query.filter(User.name.contains(alias)).all()

def create_role(**kwargs):
    role = Role(**kwargs)
    db.session.add(role)
    db.session.commit()
    return role


def create_permission(**kwargs):
    permission = Permission(**kwargs)
    db.session.add(permission)
    db.session.commit()
    return permission


def assign_role(user, role):
    user.roles.append(role)
    db.session.add(user)
    db.session.commit()
    return user


def destroy_role(user_email, role_name):
    role = get_role_by_name(role_name)
    if not role:
        print(f"Rol '{role_name}' no encontrado.")
        return None

    user = get_user_by_email(user_email)
    if not user:
        print(f"Usuario con email '{user_email}' no encontrado.")
        return None

    if role.name not in [r.name for r in user.roles]:
        print(f"El usuario no tiene el rol '{role_name}'.")
        return user

    try:
        user.roles.remove(role)
        db.session.add(user)
        db.session.commit()
        print(f"Rol '{role_name}' eliminado del usuario '{user_email}'.")
    except Exception as e:
        db.session.rollback()
        print(f"Error al eliminar el rol: {e}")
        return None

    return user


def assign_permission(role, permission):
    role.permissions.append(permission)
    db.session.add(role)
    db.session.commit()
    return role


def get_role_by_id(role_id):
    return Role.query.filter_by(id=role_id).first()


def hashing_password(password):
    """
    Hashea una contraseña
    """
    hashed = bcrypt.generate_password_hash(password).decode("utf-8")
    return hashed


def check_password(password, hashed):
    """
    Compara una contraseña con un hash
    devuelve True si coinciden, False si no
    """
    return bcrypt.check_password_hash(hashed, password)


def get_users(page, per_page):
    return User.query.paginate(page=page, per_page=per_page)


def get_roles():
    return Role.query.all()


def get_role_by_name(name):
    return Role.query.filter_by(name=name).first()


def get_user_by_id(user_id):
    return User.query.filter_by(id=user_id).first()


def get_user_by_alias(user_alias):
    return User.query.filter_by(name=user_alias).first()


def get_users_query():
    return User.query


def get_user_by_email(email):
    return User.query.filter_by(email=email).first()


def delete_user(user):
    db.session.delete(user)
    db.session.commit()


def save_user_change(user):
    db.session.add(user)
    db.session.commit()