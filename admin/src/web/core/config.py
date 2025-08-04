from os import environ


class config(object):
    SECRET_KEY = environ.get("SECRET_KEY") or "clave_secreta"
    TESTING = False


class productionConfig(config):
    MINIO_SERVER = environ.get("MINIO_SERVER")
    MINIO_ACCESS_KEY = environ.get("MINIO_ACCESS_KEY")
    MINIO_SECRET_KEY = environ.get("MINIO_SECRET_KEY")
    GCAPTCHA_SECRET_KEY = environ.get("GCAPTCHA_SECRET_KEY")
    MINIO_SECURE = True
    SQLALCHEMY_DATABASE_URI = environ.get("DATABASE_URL")
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_size": 10,
        "pool_recycle": 60,
        "pool_pre_ping": True,
    }


class developmentConfig(config):
    GCAPTCHA_SECRET_KEY = "6LdH34MqAAAAAAZ-PHgOpTsM8sz85kC_kpicrGw2"
    MINIO_SERVER = "localhost:9000"
    MINIO_ACCESS_KEY = "9sVjTPUL648vIgaRhDfI"
    MINIO_SECRET_KEY = "mR11EuM91qmCguf3u9ZErpADPj0SzVumXDjqU0eR"
    MINIO_SECURE = False
    DB_USER = "postgres"
    DB_PASSWORD = "Hola1234"
    DB_HOST = "localHost"
    DB_PORT = "5432"
    DB_NAME = "grupo39"
    SQLALCHEMY_DATABASE_URI = (
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )


class testingConfig(config):
    TESTING = True


config = {
    "production": productionConfig,
    "development": developmentConfig,
    "testing": testingConfig,
}
