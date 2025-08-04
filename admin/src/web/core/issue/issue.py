from src.web.core.database import db
from datetime import datetime


class Issue(db.Model):
    __tablename__ = "issues"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=True)
    email = db.Column(db.String(255), nullable=True)
    comment = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(255), default="sin comenzar")
    message = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    def __repr__(self):
        return f"<Contact {self.id} {self.name} {self.email} {self.message} {self.created_at} {self.updated_at}>"
