from database.db import db
from database.history import RequestHistory


def log_history(
    request_id,
    user_id,
    action,
    remarks=None
):
    """
    Store one history record.
    """

    history = RequestHistory(

        request_id=request_id,

        user_id=user_id,

        action=action,

        remarks=remarks

    )

    db.session.add(history)

    db.session.commit()