from database.db import db
from database.notification import Notification


def create_notification(user_id, barricade_id, title, message):

    notification = Notification(
        user_id=user_id,
        barricade_id=barricade_id,
        title=title,
        message=message,
        is_read=False
    )

    db.session.add(notification)

    db.session.commit()