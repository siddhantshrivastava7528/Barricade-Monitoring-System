from flask import Blueprint
from flask import render_template

from flask_login import login_required
from flask_login import current_user

from database.barricade import BarricadeRequest
from flask import request
from sqlalchemy import or_
from flask import send_file
from io import BytesIO
from openpyxl import Workbook
from flask import redirect
from flask import url_for

home_bp = Blueprint(
    "home",
    __name__
)


@home_bp.route("/")
@login_required
def home():

    # -------------------------
    # ADMIN DASHBOARD
    # -------------------------

    if current_user.role == "Admin":
        
        department_filter = request.args.get("department", "")
        status_filter = request.args.get("status", "")
        priority_filter = request.args.get("priority", "")
        search = request.args.get("search", "").strip()
        from_date = request.args.get("from_date", "")
        to_date = request.args.get("to_date", "")
        total_requests = BarricadeRequest.query.count()

        # Head Security sees everything
        if current_user.username == "Head Security":

            base_query = BarricadeRequest.query

        # Department Heads / ED Cell see only their department
        else:

            base_query = BarricadeRequest.query.filter_by(
                department=current_user.department
            )

        total_requests = base_query.count()

        pending = base_query.filter_by(
            status="Pending"
        ).count()

        assigned = base_query.filter_by(
            status="Assigned"
        ).count()

        in_progress = base_query.filter_by(
            status="In Progress"
        ).count()

        work_completed = base_query.filter_by(
            status="Work Completed"
        ).count()

        completed = base_query.filter_by(
            status="Completed"
        ).count()

        query = base_query

        if department_filter:
            query = query.filter_by(department=department_filter)

        if status_filter:
            query = query.filter_by(status=status_filter)

        if priority_filter:
            query = query.filter_by(priority=priority_filter)

        if search:

            query = query.filter(

                or_(

                    BarricadeRequest.request_number.ilike(f"%{search}%"),

                    BarricadeRequest.location_name.ilike(f"%{search}%"),

                    BarricadeRequest.village.ilike(f"%{search}%")

                )

            )
            
        if from_date:

            query = query.filter(
                BarricadeRequest.request_date >= from_date
            )

        if to_date:

            query = query.filter(
                BarricadeRequest.request_date <= to_date
            )
            
        requests = query.order_by(
            BarricadeRequest.request_date.desc()
        ).all()

        # Mark whether each request has already been assigned
        for req in requests:
            req.is_assigned = req.committee is not None

        return render_template(
            "dashboard.html",

            is_admin=True,

            total_requests=total_requests,

            pending=pending,

            assigned=assigned,

            in_progress=in_progress,

            work_completed=work_completed,

            completed=completed,

            requests=requests
        )

    # -------------------------
    # COMMITTEE DASHBOARD
    # -------------------------

    elif current_user.role == "Committee":

        from database.committee import CommitteeAssignment

        assignments = CommitteeAssignment.query.filter_by(
            chairperson_id=current_user.id
        ).all()

        assigned = len([
            a for a in assignments
            if a.barricade.status == "Assigned"
        ])

        progress = len([
            a for a in assignments
            if a.barricade.status == "In Progress"
        ])

        completed = len([
            a for a in assignments
            if a.barricade.status == "Completed"
        ])

        return render_template(
            "committee_dashboard.html",
            assignments=assignments,
            assigned=assigned,
            progress=progress,
            completed=completed
        )

    # -------------------------
    # EMPLOYEE DASHBOARD
    # -------------------------
    elif current_user.role == "Employee":
        pending = BarricadeRequest.query.filter_by(
            created_by=current_user.id,
            status="Pending"
        ).count()

        in_progress = BarricadeRequest.query.filter_by(
            created_by=current_user.id,
            status="In Progress"
        ).count()

        completed = BarricadeRequest.query.filter_by(
            created_by=current_user.id,
            status="Completed"
        ).count()

        rejected = BarricadeRequest.query.filter_by(
            created_by=current_user.id,
            status="Rejected"
        ).count()

        requests = BarricadeRequest.query.filter_by(
            created_by=current_user.id
        ).order_by(
            BarricadeRequest.created_at.desc()
        ).limit(10).all()

        return render_template(
            "dashboard.html",

            is_admin=False,

            pending=pending,
            in_progress=in_progress,
            completed=completed,
            rejected=rejected,

            requests=requests
        )
    
@home_bp.route("/export-excel")
@login_required
def export_excel():

    wb = Workbook()
    ws = wb.active
    ws.title = "Barricade Requests"

    ws.append([
        "Request No",
        "Location",
        "Department",
        "Priority",
        "Status",
        "Request Date"
    ])

    requests = BarricadeRequest.query.order_by(
        BarricadeRequest.request_date.desc()
    ).all()

    for req in requests:

        ws.append([
            req.request_number,
            req.location_name,
            req.department,
            req.priority,
            req.status,
            req.request_date.strftime("%d-%m-%Y")
            if req.request_date else ""
        ])

    excel = BytesIO()

    wb.save(excel)

    excel.seek(0)

    return send_file(

        excel,

        download_name="Barricade_Requests.xlsx",

        as_attachment=True,

        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

    )