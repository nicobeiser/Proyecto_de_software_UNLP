from datetime import datetime
from src.web.core.database import db


class Rider(db.Model):
    __tablename__ = "riders"
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(255), nullable=False)
    last_name = db.Column(db.String(255), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    birth_date = db.Column(db.Date, nullable=False)
    birth_location = db.Column(db.String(255), nullable=False)

    actual_residence_street = db.Column(db.String(255), nullable=False)
    actual_residence_number = db.Column(db.String(255), nullable=False)
    actual_residence_city = db.Column(db.String(255), nullable=False)
    actual_residence_apartment = db.Column(db.String(255), nullable=True)
    actual_residence_province = db.Column(db.String(255), nullable=False)

    phone_number = db.Column(db.String(255), nullable=False)

    emergency_contact_name = db.Column(db.String(255), nullable=False)
    emergency_contact_phone = db.Column(db.String(255), nullable=False)

    has_scholarship = db.Column(db.Boolean, nullable=False)
    scholarship_percentage = db.Column(db.Integer, nullable=True)

    has_disability_certificate = db.Column(db.Boolean, nullable=False)
    disability_name = db.Column(db.String(255), nullable=True)
    disability_type = db.Column(db.String(255), nullable=True)

    proffesionals_in_charge = db.Column(db.String(255), nullable=True)
    familiar_allowance = db.Column(db.String(255), nullable=True)

    has_pension = db.Column(db.Boolean, nullable=False)
    pension_type = db.Column(db.String(255), nullable=True)

    scholar_institution_name = db.Column(db.String(255), nullable=True)
    scholar_institution_address = db.Column(db.String(255), nullable=True)
    scholar_institution_phone = db.Column(db.String(255), nullable=True)
    scholar_institution_grade = db.Column(db.String(255), nullable=True)
    scholar_institution_observations = db.Column(db.String(255), nullable=True)

    health_insurance_number = db.Column(db.String(255), nullable=True)
    has_guardianship = db.Column(db.Boolean, nullable=True)

    documents = db.relationship("Document", backref="rider", lazy=True)
    responsible_parties = db.relationship(
        "ResponsibleParty", backref="rider", lazy=True
    )

    job_proposal = db.Column(
        db.String(255), nullable=True
    )  # Hipoterapia, Monta terapéutica, Deporte ecuestre adaptado, Actividades recreativas, Equitación.
    job_condition = db.Column(db.String(255), nullable=True)  # Regular, De baja.
    job_branch = db.Column(db.String(255), nullable=True)  # CASJ, HLP, OTRO.
    job_days = db.Column(
        db.ARRAY(db.String(255)), nullable=False, default=[]
    )  # Lunes, Martes, Miércoles, Jueves, Viernes, Sábado, Domingo.
    job_tutor_id = db.Column(db.Integer, db.ForeignKey("members.id"), nullable=True)
    job_horse_rider_id = db.Column(
        db.Integer, db.ForeignKey("members.id"), nullable=True
    )
    job_horse_id = db.Column(db.Integer, db.ForeignKey("horse.id"), nullable=True)
    job_track_assistant_id = db.Column(
        db.Integer, db.ForeignKey("members.id"), nullable=True
    )

    # Relationships
    job_tutor = db.relationship("Member", foreign_keys=[job_tutor_id])
    job_horse_rider = db.relationship("Member", foreign_keys=[job_horse_rider_id])
    job_horse = db.relationship("Horse", foreign_keys=[job_horse_id])
    job_track_assistant = db.relationship(
        "Member", foreign_keys=[job_track_assistant_id]
    )

    active = db.Column(
        db.Boolean, nullable=False, default=True
    )  # Activo o inactivo (borrado lógico).
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    def __repr__(self):
        return f"Rider {self.first_name} {self.last_name} ({self.id}) - {self.age} years old - {self.birth_date} - {self.birth_location} - {self.actual_residence_street} - {self.actual_residence_number} - {self.actual_residence_city} - {self.actual_residence_apartment} - {self.actual_residence_province} - {self.phone_number} - {self.emergency_contact_name} - {self.emergency_contact_phone} - {self.scholarship_percentage} - {self.disability_name} - {self.disability_type} - {self.proffesionals_in_charge} - {self.familiar_allowance} - {self.health_insurance_number} - {self.has_guardianship} - {self.scholar_institution_name} - {self.responsible_parties} - {self.created_at} - {self.updated_at}"


class ResponsibleParty(db.Model):
    __tablename__ = "responsible_parties"
    id = db.Column(db.Integer, primary_key=True)
    rider_id = db.Column(db.Integer, db.ForeignKey("riders.id"), nullable=False)
    relationship = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(255), nullable=False)
    last_name = db.Column(db.String(255), nullable=False)
    address = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    scholar_level = db.Column(db.String(255), nullable=False)
    occupation = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    def __repr__(self):
        return f"ResponsibleParty {self.first_name} {self.last_name} ({self.id}) - {self.relationship} - {self.id} - {self.address} - {self.phone} - {self.email} - {self.scholar_level} - {self.occupation} - {self.created_at} - {self.updated_at}"


class Document(db.Model):
    __tablename__ = "documents"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    type = db.Column(
        db.String(255), nullable=False
    )  # Entrevista, evalución, planificaciones, evolución, crónicas, documental.
    format = db.Column(db.String(255), nullable=False)  # Archivo o enlace.
    source = db.Column(db.String(255), nullable=False)  # Referencia en MINIO o enlace.
    rider_id = db.Column(db.Integer, db.ForeignKey("riders.id"), nullable=False)

    active = db.Column(
        db.Boolean, nullable=False, default=True
    )  # Activo o inactivo (borrado lógico).

    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    def __repr__(self):
        return f"Rider {self.first_name} {self.last_name} ({self.id}) - {self.age} years old - {self.birth_date} - {self.birth_location} - {self.actual_residence_street} - {self.actual_residence_number} - {self.actual_residence_city} - {self.actual_residence_apartment} - {self.actual_residence_province} - {self.phone_number} - {self.emergency_contact_name} - {self.emergency_contact_phone} - {self.scholarship_percentage} - {self.disability_name} - {self.disability_type} - {self.proffesionals_in_charge} - {self.familiar_allowance} - {self.health_insurance_number} - {self.has_guardianship} - {self.scholar_institution} - {self.responsible_parties} - {self.created_at} - {self.updated_at}"
