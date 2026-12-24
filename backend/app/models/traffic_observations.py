"""Traffic observation models distinguishing observed, estimated, and simulated data."""

from datetime import datetime
from typing import Optional
from sqlalchemy import DateTime, Float, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin, utc_now


class TrafficObservation(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "traffic_observations"
    __table_args__ = (
        Index("ix_traffic_obs_source_time", "source_id", "observed_at"),
        Index("ix_traffic_obs_org_time", "organization_id", "observed_at"),
    )

    source_id: Mapped[str] = mapped_column(
        ForeignKey("data_sources.id", ondelete="CASCADE"), nullable=False, index=True
    )
    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    road_segment_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("road_segments.id", ondelete="SET NULL"), nullable=True, index=True
    )
    intersection_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("intersections.id", ondelete="SET NULL"), nullable=True, index=True
    )
    vehicle_count: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    vehicle_class: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    average_speed: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    queue_length: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    waiting_time: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    turning_direction: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    incident_type: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    observed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    received_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, nullable=False
    )
    confidence_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    data_quality: Mapped[str] = mapped_column(String(32), default="good", nullable=False)
    observation_status: Mapped[str] = mapped_column(
        String(32), default="observed", nullable=False
    )  # observed, estimated, simulated
    dedup_hash: Mapped[Optional[str]] = mapped_column(
        String(64), unique=True, nullable=True
    )


class VehicleCount(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "vehicle_counts"

    observation_id: Mapped[str] = mapped_column(
        ForeignKey("traffic_observations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    count_value: Mapped[int] = mapped_column(Integer, nullable=False)
    interval_seconds: Mapped[int] = mapped_column(Integer, default=60, nullable=False)


class VehicleClassification(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "vehicle_classifications"

    observation_id: Mapped[str] = mapped_column(
        ForeignKey("traffic_observations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    vehicle_class: Mapped[str] = mapped_column(String(64), nullable=False)
    class_count: Mapped[int] = mapped_column(Integer, nullable=False)


class VehicleSpeedRecord(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "vehicle_speed_records"

    observation_id: Mapped[str] = mapped_column(
        ForeignKey("traffic_observations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    average_speed_kmh: Mapped[float] = mapped_column(Float, nullable=False)
    min_speed_kmh: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    max_speed_kmh: Mapped[Optional[float]] = mapped_column(Float, nullable=True)


class TrafficQueueRecord(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "traffic_queue_records"

    observation_id: Mapped[str] = mapped_column(
        ForeignKey("traffic_observations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    queue_length_meters: Mapped[float] = mapped_column(Float, nullable=False)
    waiting_time_seconds: Mapped[Optional[float]] = mapped_column(Float, nullable=True)


class TurningMovement(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "turning_movements"

    observation_id: Mapped[str] = mapped_column(
        ForeignKey("traffic_observations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    direction: Mapped[str] = mapped_column(String(32), nullable=False)  # left, right, through, u_turn
    vehicle_count: Mapped[int] = mapped_column(Integer, nullable=False)


class TrafficIncident(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "traffic_incidents"

    observation_id: Mapped[str] = mapped_column(
        ForeignKey("traffic_observations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    incident_type: Mapped[str] = mapped_column(String(64), nullable=False)
    severity: Mapped[str] = mapped_column(String(32), default="medium", nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)


class SignalObservation(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "signal_observations"

    observation_id: Mapped[str] = mapped_column(
        ForeignKey("traffic_observations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    signal_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("traffic_signals.id", ondelete="SET NULL"), nullable=True
    )
    phase_index: Mapped[int] = mapped_column(Integer, nullable=False)
    phase_state: Mapped[str] = mapped_column(String(32), nullable=False)  # green, yellow, red
