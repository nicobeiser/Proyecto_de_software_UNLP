from datetime import datetime
from src.web.core.database import db


class Profession(db.Model):
    __tablename__ = "professions"
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(
        db.String(255), nullable=False
    )  ##Va String o tengo que poner una posible seleccion? (un profession type por ejemplo)
    members = db.relationship(
        "Member", back_populates="profession"
    )  ##Acceso bidireccional
