"""Initial schema.

Revision ID: 0001
Revises:
Create Date: 2026-06-26
"""
from alembic import op
import sqlalchemy as sa


revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "users",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("email", sa.String(255), unique=True, index=True, nullable=False),
        sa.Column("full_name", sa.String(255), server_default=""),
        sa.Column("hashed_password", sa.String(255), nullable=False),
        sa.Column("role", sa.String(32), server_default="reader", nullable=False),
        sa.Column("is_active", sa.Boolean, server_default=sa.true()),
        sa.Column("is_superuser", sa.Boolean, server_default=sa.false()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "api_keys",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id", ondelete="CASCADE"), index=True),
        sa.Column("name", sa.String(128)),
        sa.Column("prefix", sa.String(16), index=True),
        sa.Column("hashed_key", sa.String(255), nullable=False),
        sa.Column("last_used_at", sa.DateTime(timezone=True)),
        sa.Column("is_active", sa.Boolean, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "audit_logs",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("user_id", sa.Integer, index=True),
        sa.Column("action", sa.String(128), index=True),
        sa.Column("target", sa.String(256)),
        sa.Column("ip", sa.String(64)),
        sa.Column("user_agent", sa.String(512)),
        sa.Column("meta", sa.JSON),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), index=True),
    )
    op.create_table(
        "saved_searches",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id", ondelete="CASCADE"), index=True),
        sa.Column("name", sa.String(255)),
        sa.Column("query", sa.String(2048)),
        sa.Column("filters", sa.JSON),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "search_history",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("user_id", sa.Integer, index=True),
        sa.Column("query", sa.String(2048)),
        sa.Column("results_count", sa.Integer, server_default="0"),
        sa.Column("duration_ms", sa.Integer, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), index=True),
    )
    op.create_table(
        "iocs",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("value", sa.String(1024), index=True),
        sa.Column("type", sa.String(32), index=True),
        sa.Column("source", sa.String(128), index=True),
        sa.Column("risk_score", sa.Float, server_default="0"),
        sa.Column("tags", sa.JSON),
        sa.Column("first_seen", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("last_seen", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("meta", sa.JSON),
    )
    op.create_index("ix_ioc_value_type", "iocs", ["value", "type"])
    op.create_table(
        "ioc_collections",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id", ondelete="CASCADE"), index=True),
        sa.Column("name", sa.String(255)),
        sa.Column("description", sa.String(1024)),
        sa.Column("ioc_ids", sa.JSON),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "cases",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id", ondelete="CASCADE"), index=True),
        sa.Column("title", sa.String(512)),
        sa.Column("summary", sa.Text),
        sa.Column("severity", sa.String(16), server_default="medium"),
        sa.Column("status", sa.String(16), server_default="open"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "case_notes",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("case_id", sa.Integer, sa.ForeignKey("cases.id", ondelete="CASCADE"), index=True),
        sa.Column("user_id", sa.Integer, index=True),
        sa.Column("body", sa.Text),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "cves",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("cve_id", sa.String(32), unique=True, index=True),
        sa.Column("description", sa.String(4096)),
        sa.Column("cvss_v3", sa.Float, index=True),
        sa.Column("severity", sa.String(16), index=True),
        sa.Column("vendor", sa.String(128), index=True),
        sa.Column("product", sa.String(128), index=True),
        sa.Column("references", sa.JSON),
        sa.Column("kev", sa.Boolean, server_default=sa.false(), index=True),
        sa.Column("published_at", sa.DateTime(timezone=True), index=True),
        sa.Column("fetched_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "threat_actors",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(255), unique=True, index=True),
        sa.Column("aliases", sa.JSON),
        sa.Column("country", sa.String(64)),
        sa.Column("motivation", sa.String(128)),
        sa.Column("mitre_techniques", sa.JSON),
        sa.Column("description", sa.String(4096)),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "malware_families",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(255), unique=True, index=True),
        sa.Column("aliases", sa.JSON),
        sa.Column("type", sa.String(64)),
        sa.Column("platforms", sa.JSON),
        sa.Column("description", sa.String(4096)),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )


def downgrade():
    for t in ["malware_families", "threat_actors", "cves", "case_notes", "cases",
              "ioc_collections", "iocs", "search_history", "saved_searches",
              "audit_logs", "api_keys", "users"]:
        op.drop_table(t)
