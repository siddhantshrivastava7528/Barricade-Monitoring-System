from flask import Blueprint
from flask import render_template

from flask_login import login_required
from flask_login import current_user

from database.committee import CommitteeAssignment

from flask import flash
from flask import redirect
from flask import url_for

from database.db import db
from database.barricade import BarricadeRequest
from database.document import Document
from utils.history_logger import log_history

committee_bp = Blueprint(
    "committee",
    __name__,
    url_prefix="/committee"
)

@committee_bp.route("/dashboard")
@login_required
def dashboard():

    if current_user.role not in ["Committee", "Admin"]:
        return "Unauthorized", 403

    assignments = CommitteeAssignment.query.filter_by(
        chairperson_id=current_user.id
    ).all()

    assigned = len(
        [a for a in assignments if a.barricade.status == "Assigned"]
    )

    progress = len(
        [a for a in assignments if a.barricade.status == "In Progress"]
    )

    completed = len(
        [a for a in assignments if a.barricade.status == "Completed"]
    )

    return render_template(
        "committee_dashboard.html",
        assignments=assignments,
        assigned=assigned,
        progress=progress,
        completed=completed
    )
    
@committee_bp.route("/request/<int:request_id>")
@login_required
def request_details(request_id):

    if current_user.role not in ["Committee", "Admin"]:
        return "Unauthorized", 403

    from database.barricade import BarricadeRequest
    from database.document import Document

    barricade = BarricadeRequest.query.get_or_404(request_id)

    if current_user.role == "Committee":

        assignment = CommitteeAssignment.query.filter_by(
            barricade_id=request_id,
            chairperson_id=current_user.id
        ).first_or_404()

    else:

        assignment = CommitteeAssignment.query.filter_by(
            barricade_id=request_id
        ).first_or_404()

    documents = Document.query.filter_by(
        barricade_id=request_id
    ).all()

    return render_template(
        "request_details.html",
        barricade=barricade,
        assignment=assignment,
        documents=documents
    )

@committee_bp.route("/start-work/<int:request_id>", methods=["POST"])
@login_required
def start_work(request_id):

    if current_user.role == "Committee":

        assignment = CommitteeAssignment.query.filter_by(
            chairperson_id=current_user.id,
            barricade_id=request_id
        ).first_or_404()

    else:

        assignment = CommitteeAssignment.query.filter_by(
            barricade_id=request_id
        ).first_or_404()

    assignment.barricade.status = "In Progress"

    db.session.commit()
    
    # ----------------------------------------
    # History Log
    # ----------------------------------------

    log_history(
        request_id=assignment.barricade.id,
        user_id=current_user.id,
        action="Work Started",
        remarks=(
            f"Work started by "
            f"{current_user.username}."
        )
    )

    flash(
        "Work started successfully.",
        "success"
    )

    return redirect(
        url_for(
            "committee.request_details",
            request_id=request_id
        )
    )
    
@committee_bp.route(
    "/work/<int:request_id>",
    methods=["GET", "POST"]
)
@login_required
def committee_work(request_id):

    if current_user.role == "Committee":

        assignment = CommitteeAssignment.query.filter_by(
            chairperson_id=current_user.id,
            barricade_id=request_id
        ).first_or_404()

    else:

        assignment = CommitteeAssignment.query.filter_by(
            barricade_id=request_id
        ).first_or_404()

    request_obj = BarricadeRequest.query.get_or_404(
        request_id
    )

    return render_template(
        "committee_work.html",
        request=request_obj,
        assignment=assignment
    )

@committee_bp.route(
    "/complete-work/<int:request_id>",
    methods=["POST"]
)
@login_required
def complete_work(request_id):
    assignment = CommitteeAssignment.query.filter_by(
    chairperson_id=current_user.id,
        barricade_id=request_id
    ).first_or_404()

    assignment.barricade.status = "Work Completed"

    db.session.commit()

    log_history(
        request_id=request_id,
        user_id=current_user.id,
        action="Work Completed",
        remarks=f"Work completed by {current_user.username}."
    )

    flash(
        "Work completed successfully.",
        "success"
    )

    return redirect(
        url_for(
            "committee.request_details",
            request_id=request_id
        )
    )