"""Model 2 (Environmental Intelligence & Emissions) database models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import DateTime, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin, utc_now
from app.database.types import GeometryType


class EmissionObservation(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    """Measured emissions from physical air-quality sensors."""

    __tablename__ = "emission_observations"

    source_id: Mapped[str] = mapped_column(
        ForeignKey("data_sources.id", ondelete="CASCADE"), nullable=False, index=True
    )
    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    co2_value: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    nox_value: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    pm25_value: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    pm10_value: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    unit: Mapped[str] = mapped_column(String(32), default="ug/m3", nullable=False)
    observed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class EmissionEstimate(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    """Model-estimated emissions derived from traffic density and vehicle classes."""

    __tablename__ = "emission_estimates"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    traffic_observation_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("traffic_observations.id", ondelete="SET NULL"), nullable=True
    )
    co2_grams: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    nox_grams: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    pm25_grams: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    pm10_grams: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    unit: Mapped[str] = mapped_column(String(32), default="g/km", nullable=False)
    methodology: Mapped[str] = mapped_column(String(120), nullable=False)
    model_version: Mapped[str] = mapped_column(String(64), nullable=False)


class PollutionHotspot(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "pollution_hotspots"

    city_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("cities.id", ondelete="SET NULL"), nullable=True, index=True
    )
    severity: Mapped[str] = mapped_column(String(32), nullable=False)
    pollutant: Mapped[str] = mapped_column(String(32), nullable=False)
    location: Mapped[Optional[str]] = mapped_column(
        GeometryType("POINT", 4326), nullable=True
    )
    detected_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, nullable=False
    )


class EnvironmentalPrediction(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "environmental_predictions"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    model_version: Mapped[str] = mapped_column(String(64), nullable=False)
    risk_level: Mapped[str] = mapped_column(String(32), nullable=False)
    confidence_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    predicted_for: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class MonitoringRecommendation(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "monitoring_recommendations"

    city_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("cities.id", ondelete="SET NULL"), nullable=True
    )
    rationale: Mapped[str] = mapped_column(Text, nullable=False)
    priority_score: Mapped[float] = mapped_column(Float, nullable=False)
    location: Mapped[Optional[str]] = mapped_column(
        GeometryType("POINT", 4326), nullable=True
    )


class EnvironmentalModelLog(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "environmental_model_logs"

    model_version: Mapped[str] = mapped_column(String(64), nullable=False)
    task_type: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    execution_time_ms: Mapped[float] = mapped_column(Float, nullable=False)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
