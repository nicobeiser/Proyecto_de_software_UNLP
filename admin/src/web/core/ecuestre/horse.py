from src.web.core.database import db
from src.web.core.members.member import Member


class Horse(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    birth_date = db.Column(db.DateTime, nullable=False)
    gender = db.Column(db.String(50), nullable=True)
    breed = db.Column(db.String(255), nullable=True)
    fur = db.Column(db.String(255), nullable=True)
    buy_or_rent = db.Column(db.String(255), nullable=True)
    entry_date = db.Column(db.DateTime, nullable=False)
    asignated_seat = db.Column(db.String(255), nullable=True)
    trainer_id = db.Column(db.Integer, db.ForeignKey("members.id"), nullable=True)
    raider_id = db.Column(db.Integer, db.ForeignKey("members.id"), nullable=True)
    type_jya = db.Column(db.String(255), nullable=True)
    horse_profile = db.Column(db.String(255), nullable=True)
    horse_evolution = db.Column(db.String(255), nullable=True)
    horse_photo = db.Column(db.String(255), nullable=True)
    horse_planning = db.Column(db.String(255), nullable=True)
    veterinary_record = db.Column(db.String(255), nullable=True)

    trainer = db.relationship(
        "Member", foreign_keys=[trainer_id], back_populates="trained_horses"
    )
    raider = db.relationship(
        "Member", foreign_keys=[raider_id], back_populates="raided_horses"
    )

    def __repr__(self):
        return f"<Horse {self.id} {self.name} {self.birth_date} {self.gender} {self.breed} {self.fur} {self.buy_or_rent}>"
