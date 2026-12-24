"""SUMO / TraCI simulation management models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin, utc_now


class SimulationScenario(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "simulation_scenarios"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    city_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("cities.id", ondelete="SET NULL"), nullable=True
    )
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    network_config_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)


class SimulationRun(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "simulation_runs"

    scenario_id: Mapped[str] = mapped_column(
        ForeignKey("simulation_scenarios.id", ondelete="CASCADE"), nullable=False, index=True
    )
    status: Mapped[str] = mapped_column(String(32), default="pending", nullable=False)
    step_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    started_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)


class SimulationVehicle(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "simulation_vehicles"

    run_id: Mapped[str] = mapped_column(
        ForeignKey("simulation_runs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    vehicle_id_sumo: Mapped[str] = mapped_column(String(64), nullable=False)
    vehicle_class: Mapped[str] = mapped_column(String(64), nullable=False)
    speed_kmh: Mapped[float] = mapped_column(Float, nullable=False)


class SimulationIntersection(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "simulation_intersections"

    run_id: Mapped[str] = mapped_column(
        ForeignKey("simulation_runs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    intersection_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("intersections.id", ondelete="SET NULL"), nullable=True
    )
    queue_length: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    waiting_time: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)


class SimulationEvent(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "simulation_events"

    run_id: Mapped[str] = mapped_column(
        ForeignKey("simulation_runs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    event_type: Mapped[str] = mapped_column(String(64), nullable=False)
    payload_json: Mapped[str] = mapped_column(Text, nullable=False)
    occurred_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, nullable=False
    )


class SimulationMetric(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "simulation_metrics"

    run_id: Mapped[str] = mapped_column(
        ForeignKey("simulation_runs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    metric_name: Mapped[str] = mapped_column(String(100), nullable=False)
    metric_value: Mapped[float] = mapped_column(Float, nullable=False)
    unit: Mapped[str] = mapped_column(String(32), default="unit", nullable=False)
