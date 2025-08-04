from flask import (
    Blueprint,
    redirect,
    render_template,
    request,
    url_for,
    jsonify,
    session,
    abort,
)
from src.web.core import rider as rider_module
from src.web.core import members as members_module
from src.web.handlers import auth as authoritation
from src.web.core import rider_payment as payment_module
from src.web.handlers.validate import validate_rider_payment_form

bp = Blueprint("payment", __name__, url_prefix="/payments")


def check_permission(permission):
    if not authoritation.has_permission(permission):
        abort(401)


@bp.route("/", methods=["GET"])
def list_payments():
    page = request.args.get("page", 1, type=int)
    check_permission("rider_payment_index")
    pagination = payment_module.get_payments(request.args, limit=1, page=page)
    payments = pagination.items
    riders = rider_module.get_all()
    members = members_module.list_member()
    return render_template(
        "riders/rider-list-payments.html",
        payments=payments,
        riders=riders,
        members=members,
        pagination=pagination,
    )


@bp.route("/get_payment/<int:payment_id>", methods=["GET"])
def get_payment(payment_id):
    payment = payment_module.get_payment_by_id(payment_id)
    response = jsonify(
        {
            "rider_id": payment.rider_id,
            "payment_date": payment.payment_date.isoformat(),
            "payment_method": payment.payment_method,
            "amount": payment.amount,
            "received_by": payment.receiver.id,
            "observations": payment.observations,
            "is_debt": payment.is_debt,
        }
    )
    return response


@bp.route("/", methods=["POST"])
def create_payment_route():
    check_permission("rider_payment_new")
    data = request.form.to_dict()
    data["is_debt"] = data.get("is_debt") == "on"
    if not validate_rider_payment_form(data):
        return redirect(url_for("payment.list_payments"))

    payment_module.create_payment(data)
    return redirect(url_for("payment.list_payments"))


@bp.route("/<int:payment_id>", methods=["POST"])
def update_payment_route(payment_id):
    check_permission("rider_payment_update")
    data = request.form.to_dict()
    data["is_debt"] = data.get("is_debt") == "on"

    payment_module.update_payment(payment_id, data)
    return redirect(url_for("payment.list_payments", payment_id=payment_id))


@bp.route("/<int:payment_id>/delete", methods=["POST"])
def delete_payment_route(payment_id):
    check_permission("rider_payment_destroy")
    payment_module.delete_payment(payment_id)
    return redirect(url_for("payment.list_payments"))
