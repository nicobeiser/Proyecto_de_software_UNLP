from datetime import datetime
from src.web.core.database import db

user_roles = db.Table(
    "user_roles",
    db.Column("user_id", db.Integer, db.ForeignKey("users.id"), primary_key=True),
    db.Column("role_id", db.Integer, db.ForeignKey("roles.id"), primary_key=True),
)



class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, default="user")
    email = db.Column(db.String(255), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    roles = db.relationship("Role", secondary=user_roles, back_populates="user")
    active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    # Relación de uno a uno con Member
    member = db.relationship("Member", uselist=False, back_populates="user")

    # Relación de uno a muchos con Content
    contents = db.relationship('Content', back_populates='user')

    def __repr__(self):
        roles_names = ", ".join([role.name for role in self.roles])
        permission_names = ", ".join(
            [permission.name for role in self.roles for permission in role.permissions]
        )
        return f"<User {self.id} {self.email} {roles_names} {permission_names} {self.active}>"