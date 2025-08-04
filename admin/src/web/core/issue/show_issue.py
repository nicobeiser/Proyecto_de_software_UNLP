from flask import Blueprint
from flask import render_template


bp = Blueprint("issue", __name__, url_prefix="/issue")


@bp.post("/")
def issue():
    # TODO: Implementar este endpoint
    return render_template("todavia no arranque")
