from flask import Blueprint
from flask import render_template
from flask import request

from flask_login import login_required
from flask_login import current_user

from database.barricade import BarricadeRequest

security_bp = Blueprint(
    "security",
    __name__
)


@security_bp.route("/dashboard")
@login_required
def dashboard():

    if current_user.role != "Head Security":

        return "Unauthorized", 403

    search = request.args.get("search", "")
    department = request.args.get("department", "")
    priority = request.args.get("priority", "")

    query = BarricadeRequest.query.filter_by(
        status="Awaiting Security Approval"
    )

    if search:

        query = query.filter(

            BarricadeRequest.request_number.ilike(f"%{search}%")

        )

    if department:

        query = query.filter_by(
            department=department
        )

    if priority:

        query = query.filter_by(
            priority=priority
        )

    requests = (
        query
        .order_by(BarricadeRequest.created_at.desc())
        .all()
    )

    pending = BarricadeRequest.query.filter_by(
        status="Awaiting Security Approval"
    ).count()

    approved = BarricadeRequest.query.filter_by(
        security_decision="Approved"
    ).count()

    returned = BarricadeRequest.query.filter_by(
        status="Returned to Department"
    ).count()
    
    return render_template(

        "security_dashboard.html",

        requests=requests,

        pending=pending,

        approved=approved,

        returned=returned
    )