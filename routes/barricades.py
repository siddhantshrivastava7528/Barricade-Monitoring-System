from datetime import date
from datetime import datetime

from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import flash

from flask_login import login_required
from flask_login import current_user

from database.db import db
from database.barricade import BarricadeRequest

import os

from werkzeug.utils import secure_filename

from database.document import Document

from database.committee import CommitteeAssignment

from utils.file_helper import (
    allowed_file,
    generate_filename
)

from flask import current_app

from flask import send_from_directory
from database.document import Document

from database.user import User
from utils.notification_helper import create_notification
from database.notification import Notification

from utils.history_logger import log_history

from database.history import RequestHistory

barricade_bp = Blueprint(
    "barricade",
    __name__
)


def generate_request_number():

    today = datetime.now().strftime("%Y%m%d")

    count = BarricadeRequest.query.count() + 1

    return f"BR-{today}-{count:04d}"


@barricade_bp.route("/new-request", methods=["GET", "POST"])
@login_required
def new_request():

    if request.method == "POST":

        request_obj = BarricadeRequest(

            request_number=generate_request_number(),

            request_date=date.today(),

            location_name=request.form["location_name"],

            location_type=request.form["location_type"],

            district=request.form["district"],

            revenue_division=request.form["revenue_division"],

            mandal=request.form["mandal"],

            village=request.form["village"],

            issue_description=request.form["issue_description"],

            priority=request.form["priority"],

            department=request.form["department"],

            estimated_loss=float(
                request.form.get("estimated_loss", 0)
            ),

            expected_completion_date=request.form.get(
                "completion_date"
            ),

            created_by=current_user.id,

            status="Pending"

        )

        db.session.add(request_obj)

        db.session.commit()

        # ----------------------------------------
        # History Log
        # ----------------------------------------

        log_history(
        request_id=request_obj.id,
        user_id=current_user.id,
        action="Request Created",
        remarks=f"Request {request_obj.request_number} created."
        )
        
        # =====================================================
        # CREATE NOTIFICATIONS
        # =====================================================

        message = (
            f"New Barricade Request\n\n"
            f"Request No : {request_obj.request_number}\n"
            f"Department : {request_obj.department}\n"
            f"Location : {request_obj.location_name}\n"
            f"Priority : {request_obj.priority}"
        )

        # ----------------------------------------
        # Notify ED Cell
        # ----------------------------------------

        ed_users = User.query.filter_by(
            role="ED Cell"
        ).all()

        for user in ed_users:

            create_notification(

                user.id,

                request_obj.id,

                "New Barricade Request",

                message

            )

        # ----------------------------------------
        # Notify Head Security
        # ----------------------------------------

        security_users = User.query.filter_by(
            role="Head Security"
        ).all()

        for user in security_users:

            create_notification(

                user.id,

                request_obj.id,

                "New Barricade Request",

                message

            )

        # ----------------------------------------
        # Notify ALL Department Heads
        # ----------------------------------------

        department_heads = User.query.filter_by(
            role="Department Head"
        ).all()

        for user in department_heads:

            create_notification(

                user.id,

                request_obj.id,

                "New Barricade Request",

                message

            )

        db.session.commit()

        # =====================================================
        # SAVE DOCUMENTS
        # =====================================================

        files = request.files.getlist("documents")

        for file in files:

            if file.filename == "":
                continue

            if not allowed_file(file.filename):
                continue

            stored_name = generate_filename(
                secure_filename(file.filename)
            )

            save_path = os.path.join(
                current_app.config["UPLOAD_FOLDER"],
                stored_name
            )

            file.save(save_path)

            document = Document(

                barricade_id=request_obj.id,

                original_filename=file.filename,

                stored_filename=stored_name,

                file_path=save_path,

                file_size=os.path.getsize(save_path),

                file_type=file.filename.rsplit(".", 1)[1],

                uploaded_by=current_user.id

            )

            db.session.add(document)

        db.session.commit()

        flash(
            "Barricade Request Created Successfully.",
            "success"
        )

        return redirect(
            url_for("barricade.my_requests")
        )

    return render_template(
        "new_request.html"
    )
    
@barricade_bp.route("/my-requests")
@login_required
def my_requests():

    if current_user.role == "Admin":

        requests = (
            BarricadeRequest.query
            .order_by(BarricadeRequest.created_at.desc())
            .all()
        )

    else:

        requests = (
            BarricadeRequest.query
            .filter_by(created_by=current_user.id)
            .order_by(BarricadeRequest.created_at.desc())
            .all()
        )

    return render_template(
        "my_requests.html",
        requests=requests
    )
    

@barricade_bp.route("/request/<int:request_id>")
@login_required
def request_details(request_id):

    # -------------------------------------------------
    # ADMIN
    # -------------------------------------------------

    if current_user.role == "Admin":

        barricade = BarricadeRequest.query.get_or_404(request_id)

    # -------------------------------------------------
    # REQUEST CREATOR
    # -------------------------------------------------

    elif current_user.id == BarricadeRequest.query.get_or_404(
        request_id
    ).created_by:

        barricade = BarricadeRequest.query.get_or_404(request_id)

    # -------------------------------------------------
    # ED CELL
    # -------------------------------------------------

    elif current_user.role == "ED Cell":

        barricade = BarricadeRequest.query.get_or_404(request_id)

    # -------------------------------------------------
    # HEAD SECURITY
    # -------------------------------------------------

    elif current_user.role == "Head Security":

        barricade = BarricadeRequest.query.get_or_404(request_id)

    # -------------------------------------------------
    # DEPARTMENT HEAD
    # -------------------------------------------------

    elif current_user.role == "Department Head":

        barricade = BarricadeRequest.query.get_or_404(request_id)

    # -------------------------------------------------
    # COMMITTEE
    # -------------------------------------------------

    elif current_user.role == "Committee":

        barricade = BarricadeRequest.query.get_or_404(request_id)

    else:

        flash(
            "You are not authorized to view this request.",
            "danger"
        )

        return redirect(
            url_for("dashboard.dashboard")
        )

    documents = Document.query.filter_by(
        barricade_id=request_id
    ).all()

    history = (
        RequestHistory.query
        .filter_by(request_id=request_id)
        .order_by(RequestHistory.created_at.asc())
        .all()
    )
    
    assignment = CommitteeAssignment.query.filter_by(
        barricade_id=request_id
    ).first()
    
    is_committee_page = False

    # ==================================================
    # CAN THIS USER CLOSE THE REQUEST?
    # ==================================================

    can_department_close = (

    current_user.role == "Department Head"

    and

    current_user.department == barricade.department

    and

    barricade.status == "Work Completed"

    )

    can_security_decide = (

    current_user.role == "Head Security"

    and

    barricade.status == "Awaiting Security Approval"

    )

    return render_template(

        "request_details.html",

        barricade=barricade,

        documents=documents,

        assignment=assignment,

        history=history,

        can_department_close=can_department_close,

        can_security_decide=can_security_decide

    )
    
@barricade_bp.route("/download/<int:document_id>")
@login_required
def download_document(document_id):

    document = Document.query.get_or_404(document_id)

    return send_from_directory(
        current_app.config["UPLOAD_FOLDER"],
        document.stored_filename,
        as_attachment=True,
        download_name=document.original_filename
    )

@barricade_bp.route("/print/<int:request_id>")
@login_required
def print_request(request_id):

    request = BarricadeRequest.query.get_or_404(request_id)

    assignment = CommitteeAssignment.query.filter_by(
        barricade_id=request.id
    ).first()

    return render_template(
        "print_request.html",
        request=request,
        assignment=assignment
    )
    
@barricade_bp.route(
    "/request/<int:request_id>/close",
    methods=["POST"]
)
@login_required
def close_request(request_id):

    barricade = BarricadeRequest.query.get_or_404(
        request_id
    )

    if barricade.status != "Work Completed":

        flash(
            "Committee must complete the work before the Department Head can review this request.",
            "warning"
        )

        return redirect(
            url_for(
                "barricade.request_details",
                request_id=request_id
            )
        )

    if not (

        current_user.role == "Department Head"

        and

        current_user.department == barricade.department

    ):

        flash(
            "You are not authorized to review this request.",
            "danger"
        )

        return redirect(
            url_for(
                "barricade.request_details",
                request_id=request_id
            )
        )

    remark = request.form.get("department_remark")

    barricade.department_remark = remark

    barricade.status = "Awaiting Security Approval"

    db.session.commit()

    log_history(
        request_id=barricade.id,
        user_id=current_user.id,
        action="Submitted for Security Approval",
        remarks=remark
    )

    message = (
        f"Department Head has reviewed request "
        f"{barricade.request_number}. Please approve or reject it."
    )

    security_users = User.query.filter_by(
        role="Head Security"
    ).all()

    for user in security_users:

        create_notification(

            user.id,

            barricade.id,

            "Security Approval Required",

            message

        )

    flash(
        "Department remark submitted successfully. The request has been forwarded to the Head of Security for approval.",
        "success"
    )

    return redirect(
        url_for(
            "barricade.request_details",
            request_id=request_id
        )
    )


@barricade_bp.route(
    "/request/<int:request_id>/security-decision",
    methods=["POST"]
)
@login_required
def security_decision(request_id):

    barricade = BarricadeRequest.query.get_or_404(
        request_id
    )

    if current_user.role != "Head Security":

        flash(
            "You are not authorized to approve or reject this request.",
            "danger"
        )

        return redirect(
            url_for(
                "barricade.request_details",
                request_id=request_id
            )
        )

    if barricade.status != "Awaiting Security Approval":

        flash(
            "This request is not pending security approval.",
            "warning"
        )

        return redirect(
            url_for(
                "barricade.request_details",
                request_id=request_id
            )
        )

    decision = request.form.get("decision")

    if decision not in ["Approved", "Rejected"]:

        flash(
            "Please choose approve or reject.",
            "warning"
        )

        return redirect(
            url_for(
                "barricade.request_details",
                request_id=request_id
            )
        )

    remark = request.form.get("security_remark")

    barricade.security_decision = decision

    barricade.security_remark = remark

    barricade.security_reviewed_by = current_user.id

    barricade.security_reviewed_at = datetime.now()

    if decision == "Approved":

        barricade.status = "Completed"

        barricade.closed_by = current_user.id

        barricade.closed_at = datetime.now()

    else:

        barricade.status = "Returned to Department"

    db.session.commit()

    log_history(
    request_id=barricade.id,
    user_id=current_user.id,
    action=f"Security {decision}",
    remarks=remark
)
    if decision == "Approved":

        message = (
            f"Request {barricade.request_number} has been "
            f"approved by Head Security."
        )

    else:

        message = (
            f"Request {barricade.request_number} has been "
            f"returned by Head Security.\n\n"
            f"Reason:\n{remark}"
        )

    create_notification(

        barricade.created_by,

        barricade.id,

        f"Request {decision}",

        message

    )

    ed_users = User.query.filter_by(
        role="ED Cell"
    ).all()

    for user in ed_users:

        create_notification(

            user.id,

            barricade.id,

            f"Request {decision}",

            message

        )

    department_heads = User.query.filter_by(
        role="Department Head",
        department=barricade.department
    ).all()

    for user in department_heads:

        create_notification(

            user.id,

            barricade.id,

            f"Request {decision}",

            message

        )

    db.session.commit()
    
    if decision == "Approved":

        flash(
            "Request approved successfully.",
            "success"
        )

    else:

        flash(
            "Request returned to the Department.",
            "warning"
        )
    
    return redirect(
        url_for(
            "barricade.request_details",
            request_id=request_id
        )
    )
