from datetime import datetime

from database.db import db


class ProgressStep(db.Model):

    __tablename__ = "progress_steps"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    barricade_id = db.Column(
        db.Integer,
        db.ForeignKey("barricade_requests.id"),
        nullable=False
    )

    step_number = db.Column(
        db.Integer,
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    scheduled_date = db.Column(
        db.Date
    )

    actual_date = db.Column(
        db.Date
    )

    remarks = db.Column(
        db.Text
    )

    completed = db.Column(
        db.Boolean,
        default=False
    )

    completed_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id")
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    barricade = db.relationship(
        "BarricadeRequest",
        backref="progress_steps"
    )

    completed_user = db.relationship(
        "User",
        foreign_keys=[completed_by]
    )

    def __repr__(self):

        return f"<Progress Step {self.step_number}>"