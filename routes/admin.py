from flask import Blueprint
from flask import redirect
from flask import url_for

from flask_login import login_required
from flask_login import current_user

from flask import request
from flask import flash
from flask import redirect
from flask import url_for
from flask import render_template
from flask import redirect
from flask import url_for
from database.user import User
from database.barricade import BarricadeRequest
from database.committee import CommitteeAssignment
from database.committee import CommitteeMember

from database.db import db
from utils.history_logger import log_history

admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)


@admin_bp.route("/dashboard")
@login_required
def dashboard():

    if current_user.role != "Admin":
        return "Unauthorized", 403

    pending = BarricadeRequest.query.filter_by(
        status="Pending"
    ).count()

    assigned = BarricadeRequest.query.filter_by(
        status="Assigned"
    ).count()

    in_progress = BarricadeRequest.query.filter_by(
        status="In Progress"
    ).count()

    completed = BarricadeRequest.query.filter_by(
        status="Completed"
    ).count()

    requests = BarricadeRequest.query.order_by(
        BarricadeRequest.created_at.desc()
    ).all()
    for req in requests:

        req.is_assigned = req.committee is not None
        
    return render_template(
        "admin_dashboard.html",
        pending=pending,
        assigned=assigned,
        in_progress=in_progress,
        completed=completed,
        requests=requests
    )


@admin_bp.route("/assign/<int:request_id>", methods=["GET", "POST"])
@login_required
def assign_committee(request_id):
    
    if current_user.role != "Admin":
        flash("Only administrators can assign committee members.",
        "danger")
        
        return redirect(url_for("home.home"))

    barricade = BarricadeRequest.query.get_or_404(request_id)
    
        # Super Admin can assign every request
    if current_user.username != "Head Security":

        if barricade.department != current_user.department:

            flash(
                "You can only assign requests of your department.",
                "danger"
            )

            return redirect(url_for("home.home"))

    users = User.query.order_by(User.username).all()

    if request.method == "POST":

        chairperson_id = request.form.get("chairperson")

        member_ids = request.form.getlist("members")

        due_date = request.form.get("due_date")

        remarks = request.form.get("remarks")

        assignment = CommitteeAssignment(

            barricade_id=barricade.id,

            chairperson_id=chairperson_id,

            assigned_by=current_user.id,

            due_date=due_date,

            remarks=remarks

        )

        db.session.add(assignment)

        db.session.flush()

        for member_id in member_ids:

            db.session.add(

                CommitteeMember(

                    committee_id=assignment.id,

                    user_id=member_id

                )

            )

        barricade.status = "Assigned"

        db.session.commit()
        # ----------------------------------------
        # History Log
        # ----------------------------------------

        log_history(
            request_id=request_id,
            user_id=current_user.id,
            action="Committee Assigned",
            remarks=(
                f"Committee assigned to "
                f"{assignment.chairperson.username}"
            )
        )
        flash("Committee assigned successfully.", "success")

        return redirect(url_for("admin.dashboard"))

    return render_template(

        "assign_committee.html",

        barricade=barricade,

        users=users

    )
    
@admin_bp.route("/monitor/<int:request_id>")
@login_required
def monitor_committee(request_id):

    barricade = BarricadeRequest.query.get_or_404(request_id)

    assignment = CommitteeAssignment.query.filter_by(
        barricade_id=request_id
    ).first()

    return render_template(
        "monitor_committee.html",
        barricade=barricade,
        assignment=assignment
    )