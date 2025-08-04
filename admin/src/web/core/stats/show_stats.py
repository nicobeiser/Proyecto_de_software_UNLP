from src.web.core.payments import list_payment
from src.web.core.members import list_member
from src.web.core.ecuestre import list_horse
from flask import Blueprint, render_template
import json
from flask import abort, request
from src.web.handlers import auth as authoritation

bp = Blueprint("stats", __name__, url_prefix="/stats")

@bp.route("/graphs_menu", methods=["GET"])
def graphs_menu():
    """
    Muestra el menú de gráficos.
    return: render_template con los datos necesarios para mostrar los gráficos.
    """
    if not authoritation.has_permission("graphs_index"):
        return abort(401)

    payments = list_payment()
    members = list_member()
    riders = list_horse()

    methods = ["Honorarios", "Proveedor", "Gastos Varios"]
    method_counts = {method: 0 for method in methods}
    for payment in payments:
        if payment.method in method_counts:
            method_counts[payment.method] += 1


    profession_types = [
        "Psicologo/a", "Psicomotricista", "Médico/a", "Kinesiólogo/a",
        "Terapista Ocupacional", "Psicopedagogo/a", "Docente", "Profesor",
        "Fonoaudiólogo/a", "Veterinario/a", "Otro"
    ]
    professions = {profession: 0 for profession in profession_types}

    # Incrementar profesiones según los miembros
    for member in members:
        profession = member.profession.description
        if profession in professions:
            professions[profession] += 1

    riders_types = ["Hipoterapia", "Monta Terapéutica", "Deporte Ecuestre Adaptado", "Actividades Recreativas","Equitación"] 
    riders_types_counts = {rider_type: 0 for rider_type in riders_types}
    for rider in riders:
        if rider.type_jya and rider.type_jya in riders_types_counts:
            riders_types_counts[rider.type_jya] += 1

       


    method_counts_json = json.dumps(
        [{"value": count, "name": method} for method, count in method_counts.items()]
    )
    professions_json = json.dumps(
        [{"value": count, "name": profession} for profession, count in professions.items()]
    )

    rider_types_counts_json = json.dumps(
        [{"value": count, "name": rider_type} for rider_type, count in riders_types_counts.items()]
    )


    return render_template(
        "stats/graphs_menu.html",
        method_counts_json=method_counts_json,
        professions_json=professions_json,
        rider_types_counts_json=rider_types_counts_json,
    )