from datetime import datetime
from src.web.core.database import db


class Job(db.Model):
    __tablename__ = "jobs"
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(
        db.String(255), nullable=False
    )  ##Va String o tengo que poner una posiuble seleccion?
    members = db.relationship("Member", back_populates="job")  ##Acceso bidireccional
