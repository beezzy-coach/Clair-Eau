"""Schéma initial : communes et analyses d'eau.

Revision ID: 0001
Revises:
Create Date: 2026-12-10
"""
import sqlalchemy as sa

from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "communes",
        sa.Column("insee", sa.String(5), primary_key=True),
        sa.Column("name", sa.String(120), nullable=False, index=True),
        sa.Column("postcode", sa.String(5), nullable=False),
        sa.Column("department", sa.String(3), nullable=False),
        sa.Column("population", sa.Integer),
        sa.Column("lat", sa.Float, nullable=False),
        sa.Column("lon", sa.Float, nullable=False),
    )
    op.create_table(
        "water_samples",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("insee", sa.String(5), sa.ForeignKey("communes.insee", ondelete="CASCADE"), nullable=False),
        sa.Column("network_name", sa.String(200), nullable=False),
        sa.Column("sampled_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("parameter_code", sa.String(10), nullable=False),
        sa.Column("parameter_label", sa.String(200), nullable=False),
        sa.Column("value", sa.Float),
        sa.Column("unit", sa.String(30), nullable=False),
        sa.Column("limit_value", sa.Float),
        sa.Column("source_url", sa.String(500), nullable=False),
    )
    op.create_index("ix_water_samples_insee_date", "water_samples", ["insee", "sampled_at"])


def downgrade() -> None:
    op.drop_table("water_samples")
    op.drop_table("communes")
