from minio import Minio

class Storage:
    def __init__(self, app=None):
        self._client = None
        if app is not None:
            self.init_app(app)

    def init_app(self, app):
        """
        Inicializa el cliente de MinIO y lo adjunta al contexto de la aplicación Flask.
        Args:
            app (Flask): La instancia de la aplicación Flask.
        Returns:
            Flask: La instancia de la aplicación Flask con el cliente de MinIO adjunto.
            Se esperan las siguientes claves de configuración en la configuración de la aplicación Flask:
            - MINIO_SERVER (str): La URL del servidor de MinIO.
            - MINIO_ACCESS_KEY (str): La clave de acceso para el servidor de MinIO.
            - MINIO_SECRET_KEY (str): La clave secreta para el servidor de MinIO.
            - MINIO_SECURE (bool, opcional): Si se debe usar HTTPS. Por defecto es False.
        """
        minio_server = app.config.get("MINIO_SERVER")
        access_key = app.config.get("MINIO_ACCESS_KEY")
        secret_key = app.config.get("MINIO_SECRET_KEY")
        secure = app.config.get("MINIO_SECURE", False) # Por defecto, no se usa HTTPS para el SV local, para el SV dela catedra, se debe cambiar a True
        
        
        self._client = Minio(
            minio_server, access_key=access_key, secret_key=secret_key, secure=secure
        )

        
        app.storage = self

        return app
    
    @property
    def client(self):
        """
        Devuelve el cliente de MinIO
        """
        return self._client
    
    @client.setter
    def client(self, client):
        """
        Establece el cliente de MinIO
        """
        self._client = client

storage = Storage()    
    
        
    