from flask import Blueprint
from flask import render_template

from flask_login import login_required
from flask_login import current_user

from database.notification import Notification
from database.db import db


notifications_bp = Blueprint(
    "notifications",
    __name__
)


@notifications_bp.route("/notifications")
@login_required
def notifications():

    notifications = (
        Notification.query
        .filter_by(user_id=current_user.id)
        .order_by(Notification.created_at.desc())
        .all()
    )

    # Mark unread notifications as read
    for notification in notifications:

        if not notification.is_read:
            notification.is_read = True

    db.session.commit()

    return render_template(
        "notifications.html",
        notifications=notifications
    )