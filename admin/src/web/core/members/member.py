from datetime import datetime
from src.web.core.database import db


class Member(db.Model):
    __tablename__ = "members"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    surname = db.Column(db.String(255), nullable=False)
    dni = db.Column(db.String(255), unique=True, nullable=False)
    address = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    locality = db.Column(db.String(255), nullable=False)
    phone_number = db.Column(db.String(255), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=True)
    emergency_contact_name = db.Column(db.String(255), nullable=False)
    emergency_contact_phone = db.Column(db.String(255), nullable=False)
    health_insurance = db.Column(db.String(255), nullable=False)
    health_insurance_number = db.Column(db.Integer, nullable=False)
    condicion = db.Column(db.String(255), nullable=False)
    active = db.Column(db.Boolean, default=True)
    cv = db.Column(db.String(255), nullable=True)
    copy_dni = db.Column(db.String(255), nullable=True)
    degree = db.Column(db.String(255), nullable=True)
    linked_user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    profession_id = db.Column(
        db.Integer, db.ForeignKey("professions.id"), nullable=False
    )  
    job_id = db.Column(
        db.Integer, db.ForeignKey("jobs.id"), nullable=False
    )  

    ##Relaciones
    trained_horses = db.relationship(
        "Horse", foreign_keys="[Horse.trainer_id]", back_populates="trainer"
    )
    raided_horses = db.relationship(
        "Horse", foreign_keys="[Horse.raider_id]", back_populates="raider"
    )
    profession_id = db.Column(
        db.Integer, db.ForeignKey("professions.id"), nullable=False
    )  
    job_id = db.Column(
        db.Integer, db.ForeignKey("jobs.id"), nullable=False
    )  
   
    user = db.relationship("User", back_populates="member")
    profession = db.relationship("Profession", back_populates="members")
    job = db.relationship("Job", back_populates="members")
   
