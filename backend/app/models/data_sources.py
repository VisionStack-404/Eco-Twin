"""Data source management, ingestion jobs, uploads, and health status models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import DateTime, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.database.types import GeometryType


class DataSource(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "data_sources"
    __table_args__ = (
        Index("ix_data_sources_org_status", "organization_id", "status"),
    )

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    source_name: Mapped[str] = mapped_column(String(200), nullable=False)
    source_type: Mapped[str] = mapped_column(
        String(64), nullable=False
    )  # government_api, physical_sensor, external_api, terminal, dataset_upload, sumo_traci
    provider: Mapped[Optional[str]] = mapped_column(String(120), nullable=True)
    connection_type: Mapped[str] = mapped_column(
        String(64), nullable=False
    )  # rest, websocket, mqtt, file_upload, traci
    data_format: Mapped[str] = mapped_column(String(32), nullable=False)  # json, csv, geojson
    location: Mapped[Optional[str]] = mapped_column(
        GeometryType("POINT", 4326), nullable=True
    )
    update_frequency: Mapped[Optional[int]] = mapped_column(
        Integer, nullable=True
    )  # seconds
    status: Mapped[str] = mapped_column(String(32), default="active", nullable=False)
    last_sync_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )


class SourceCredentialsMetadata(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    """Stores only secret references (env var / secrets manager key), never raw secrets."""

    __tablename__ = "source_credentials_metadata"

    source_id: Mapped[str] = mapped_column(
        ForeignKey("data_sources.id", ondelete="CASCADE"), nullable=False, unique=True
    )
    auth_type: Mapped[str] = mapped_column(String(64), nullable=False)  # api_key, oauth2, none
    secret_ref: Mapped[str] = mapped_column(
        String(255), nullable=False
    )  # e.g. ENV:GOV_TRAFFIC_API_KEY


class IngestionJob(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "ingestion_jobs"

    source_id: Mapped[str] = mapped_column(
        ForeignKey("data_sources.id", ondelete="CASCADE"), nullable=False, index=True
    )
    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    status: Mapped[str] = mapped_column(String(32), default="pending", nullable=False)
    records_received: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_accepted: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_rejected: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    started_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)


class IngestionLog(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "ingestion_logs"

    job_id: Mapped[str] = mapped_column(
        ForeignKey("ingestion_jobs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    level: Mapped[str] = mapped_column(String(16), nullable=False)  # INFO, WARN, ERROR
    message: Mapped[str] = mapped_column(Text, nullable=False)


class DataUpload(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "data_uploads"

    source_id: Mapped[str] = mapped_column(
        ForeignKey("data_sources.id", ondelete="CASCADE"), nullable=False, index=True
    )
    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    uploaded_by: Mapped[Optional[str]] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    filename: Mapped[str] = mapped_column(String(255), nullable=False)
    file_format: Mapped[str] = mapped_column(String(32), nullable=False)
    file_size_bytes: Mapped[int] = mapped_column(Integer, nullable=False)
    checksum_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(32), default="uploaded", nullable=False)


class SourceHealthStatus(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "source_health_status"

    source_id: Mapped[str] = mapped_column(
        ForeignKey("data_sources.id", ondelete="CASCADE"), nullable=False, unique=True
    )
    health_state: Mapped[str] = mapped_column(
        String(32), default="unknown", nullable=False
    )  # healthy, degraded, offline, unknown
    last_heartbeat_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    error_count_24h: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    last_error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
