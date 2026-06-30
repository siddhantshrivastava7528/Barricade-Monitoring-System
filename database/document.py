from datetime import datetime

from database.db import db


class Document(db.Model):

    __tablename__ = "documents"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    barricade_id = db.Column(
        db.Integer,
        db.ForeignKey("barricade_requests.id"),
        nullable=False
    )

    original_filename = db.Column(
        db.String(255),
        nullable=False
    )

    stored_filename = db.Column(
        db.String(255),
        nullable=False
    )

    file_path = db.Column(
        db.String(500),
        nullable=False
    )

    file_size = db.Column(
        db.Integer
    )

    file_type = db.Column(
        db.String(100)
    )

    uploaded_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    uploaded_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    barricade = db.relationship(
        "BarricadeRequest",
        backref="documents"
    )

    uploader = db.relationship(
        "User",
        foreign_keys=[uploaded_by]
    )

    def __repr__(self):

        return f"<Document {self.original_filename}>"