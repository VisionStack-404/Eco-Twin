"""Analytics, reporting, dashboard metrics, and export models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import DateTime, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin, utc_now


class AnalyticsResult(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "analytics_results"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    city_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("cities.id", ondelete="SET NULL"), nullable=True
    )
    metric_key: Mapped[str] = mapped_column(String(100), nullable=False)
    metric_value: Mapped[float] = mapped_column(Float, nullable=False)
    dimensions_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)


class TrafficReport(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "traffic_reports"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    summary_json: Mapped[str] = mapped_column(Text, nullable=False)
    period_start: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    period_end: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class EnvironmentalReport(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "environmental_reports"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    summary_json: Mapped[str] = mapped_column(Text, nullable=False)
    period_start: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    period_end: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class OrganizationReport(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "organization_reports"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    report_type: Mapped[str] = mapped_column(String(64), nullable=False)
    payload_json: Mapped[str] = mapped_column(Text, nullable=False)


class DashboardMetric(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "dashboard_metrics"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    widget_key: Mapped[str] = mapped_column(String(100), nullable=False)
    value_json: Mapped[str] = mapped_column(Text, nullable=False)
    computed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, nullable=False
    )


class ReportExport(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "report_exports"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    export_format: Mapped[str] = mapped_column(String(16), nullable=False)  # csv, json, pdf
    status: Mapped[str] = mapped_column(String(32), default="ready", nullable=False)
    file_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
