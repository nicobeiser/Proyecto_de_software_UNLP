from src.web.core.ecuestre.horse import Horse
from src.web.core.database import db


def list_horse():
    return Horse.query.all()


def create_horse(**kwargs):
    horse = Horse(**kwargs)
    db.session.add(horse)
    db.session.commit()
    return horse


def get_horses_query():
    return Horse.query


def delete_horse(horse_id):
    horse = Horse.query.get(horse_id)
    db.session.delete(horse)
    db.session.commit()
    return horse


def get_horse_by_id(horse_id):
    return Horse.query.get(horse_id)


def save_horse_change(horse):
    db.session.add(horse)
    db.session.commit()
    return horse
