from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

db = SQLAlchemy()


def init_app(app):
    db.init_app(app)
    config_db(app)


def config_db(app):

    @app.teardown_request  # cuando se termina el request que se termine la conexion
    def close_session(exception=None):
        db.session.close()


def reset_db():
    print("Eliminando base de datos")
    db.drop_all()
    print("Creando base de datos")
    db.create_all()
    print("Hecho")
