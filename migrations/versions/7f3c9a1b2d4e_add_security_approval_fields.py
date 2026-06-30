"""Add security approval fields

Revision ID: 7f3c9a1b2d4e
Revises: 01c94bbb27c3
Create Date: 2026-06-29 15:30:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "7f3c9a1b2d4e"
down_revision = "01c94bbb27c3"
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table("barricade_requests", schema=None) as batch_op:
        batch_op.add_column(sa.Column("security_decision", sa.String(length=20), nullable=True))
        batch_op.add_column(sa.Column("security_remark", sa.Text(), nullable=True))
        batch_op.add_column(sa.Column("security_reviewed_by", sa.Integer(), nullable=True))
        batch_op.add_column(sa.Column("security_reviewed_at", sa.DateTime(), nullable=True))
        batch_op.create_foreign_key(
            "fk_barricade_requests_security_reviewed_by_users",
            "users",
            ["security_reviewed_by"],
            ["id"]
        )


def downgrade():
    with op.batch_alter_table("barricade_requests", schema=None) as batch_op:
        batch_op.drop_constraint(
            "fk_barricade_requests_security_reviewed_by_users",
            type_="foreignkey"
        )
        batch_op.drop_column("security_reviewed_at")
        batch_op.drop_column("security_reviewed_by")
        batch_op.drop_column("security_remark")
        batch_op.drop_column("security_decision")
