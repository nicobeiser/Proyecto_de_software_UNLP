from datetime import datetime
from src.web.core.database import db

class Payment(db.Model):
    __tablename__ = "payments"
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    date = db.Column(db.Date, nullable=False)
    method = db.Column(db.String(255), nullable=False)
    description = db.Column(db.String(255), nullable=False)
    beneficiary = db.Column(db.String(255), db.ForeignKey('members.dni'), nullable=True)

    ##deberia crear una relacion a member???