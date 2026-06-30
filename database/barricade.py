from datetime import datetime

from database.db import db


class BarricadeRequest(db.Model):

    __tablename__ = "barricade_requests"

    id = db.Column(db.Integer, primary_key=True)

    request_number = db.Column(
        db.String(30),
        unique=True,
        nullable=False
    )

    request_date = db.Column(
        db.Date,
        nullable=False
    )

    location_name = db.Column(
        db.String(150),
        nullable=False
    )

    location_type = db.Column(
        db.String(100),
        nullable=False
    )

    district = db.Column(
        db.String(100),
        nullable=False
    )

    revenue_division = db.Column(
        db.String(100)
    )

    mandal = db.Column(
        db.String(100)
    )

    village = db.Column(
        db.String(100)
    )

    issue_description = db.Column(
        db.Text,
        nullable=False
    )

    number_of_issues = db.Column(
        db.Integer,
        default=1
    )

    expected_completion_date = db.Column(
        db.Date
    )

    priority = db.Column(
        db.String(20),
        nullable=False
    )
    
    department = db.Column(
    db.String(100),
    nullable=False
    )

    estimated_loss = db.Column(
        db.Float,
        default=0
    )

    impacted_resource = db.Column(
        db.String(150)
    )

    status = db.Column(
        db.String(30),
        default="Pending"
    )
    department_remark = db.Column(
        db.Text,
        nullable=True
    )

    security_decision = db.Column(
        db.String(20),
        nullable=True
    )

    security_remark = db.Column(
        db.Text,
        nullable=True
    )

    security_reviewed_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )

    security_reviewed_at = db.Column(
        db.DateTime,
        nullable=True
    )

    closed_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )

    closed_at = db.Column(
        db.DateTime,
        nullable=True
    )
    
    created_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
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
    
    creator = db.relationship(
        "User",
        foreign_keys=[created_by],
        backref="created_barricade_requests"
    )
    
    closed_by_user = db.relationship(
        "User",
        foreign_keys=[closed_by],
        backref="closed_barricade_requests"
    )

    security_reviewed_by_user = db.relationship(
        "User",
        foreign_keys=[security_reviewed_by],
        backref="security_reviewed_barricade_requests"
    )
  
    committee = db.relationship(
    "CommitteeAssignment",
    back_populates="barricade",
    uselist=False
    )
    
    history = db.relationship(
    "RequestHistory",
    back_populates="barricade",
    cascade="all, delete-orphan",
    lazy=True   
    )

    def __repr__(self):

        return f"<Barricade {self.request_number}>"