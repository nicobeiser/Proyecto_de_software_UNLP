from src.web.core.database import db
from src.web.core.auth.user import user_roles


class Role(db.Model):
    __tablename__ = "roles"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    user = db.relationship("User", secondary=user_roles, back_populates="roles")
    permissions = db.relationship(
        "Permission", secondary="role_permissions", back_populates="roles"
    )  # Definir la relación


    def __repr__(self):
        return f"<Role {self.name}>"