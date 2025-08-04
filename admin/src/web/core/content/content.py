from src.web.core.database import db
from datetime import datetime

class Content(db.Model):
    __tablename__ = "contents"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=True)
    body = db.Column(db.Text, nullable=True)
    pompadour = db.Column(db.String(255), nullable=True)
    published_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    state = db.Column(db.String(255), nullable=True)

    user = db.relationship("User", back_populates="contents")
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    def __repr__(self):
        return f"<Content {self.id} {self.title} {self.pompadour} {self.body} {self.created_at} {self.updated_at}>"
