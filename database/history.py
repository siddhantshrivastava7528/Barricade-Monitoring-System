from database.db import db


class RequestHistory(db.Model):

    __tablename__ = "request_history"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    request_id = db.Column(
        db.Integer,
        db.ForeignKey("barricade_requests.id"),
        nullable=False
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    action = db.Column(
        db.String(150),
        nullable=False
    )

    remarks = db.Column(
        db.Text
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    # -----------------------------
    # Relationships
    # -----------------------------

    barricade = db.relationship(
    "BarricadeRequest",
    back_populates="history"
    )

    user = db.relationship(
        "User",
        backref="request_history"
    )