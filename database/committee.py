from datetime import datetime

from database.db import db


class CommitteeAssignment(db.Model):

    __tablename__ = "committee_assignments"

    id = db.Column(db.Integer, primary_key=True)

    barricade_id = db.Column(
        db.Integer,
        db.ForeignKey("barricade_requests.id"),
        nullable=False
    )

    chairperson_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    assigned_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    due_date = db.Column(db.Date)

    remarks = db.Column(db.Text)

    assigned_on = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    status = db.Column(
        db.String(20),
        default="Assigned"
    )

    # -----------------------------
    # Relationships
    # -----------------------------

    barricade = db.relationship(
        "BarricadeRequest",
        back_populates="committee"
    )

    chairperson = db.relationship(
        "User",
        foreign_keys=[chairperson_id]
    )

    assigned_user = db.relationship(
        "User",
        foreign_keys=[assigned_by]
    )

    members = db.relationship(
        "CommitteeMember",
        back_populates="committee",
        cascade="all, delete-orphan"
    )


class CommitteeMember(db.Model):

    __tablename__ = "committee_members"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    committee_id = db.Column(
        db.Integer,
        db.ForeignKey("committee_assignments.id"),
        nullable=False
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    committee = db.relationship(
        "CommitteeAssignment",
        back_populates="members"
    )

    user = db.relationship(
        "User"
    )