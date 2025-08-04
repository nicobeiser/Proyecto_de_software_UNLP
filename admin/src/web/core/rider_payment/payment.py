from datetime import datetime
from src.web.core.database import db


class Payment_rider(db.Model):
    __tablename__ = "payments_rider"

    id = db.Column(db.Integer, primary_key=True)
    rider_id = db.Column(db.Integer, db.ForeignKey("riders.id"), nullable=False)
    payment_date = db.Column(db.Date, nullable=False, default=datetime.now())
    payment_method = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    received_by = db.Column(db.Integer, db.ForeignKey("members.id"), nullable=False)
    observations = db.Column(db.Text, nullable=True)
    is_debt = db.Column(db.Boolean, default=False)

    rider = db.relationship("Rider", backref=db.backref("payments_rider", lazy=True))
    receiver = db.relationship(
        "Member", backref=db.backref("received_payments", lazy=True)
    )

    def __repr__(self):
        return f"Payment {self.id} - {self.payment_date} - {self.payment_method} - {self.amount} - {self.received_by} - {self.observations} - {self.is_debt}"
