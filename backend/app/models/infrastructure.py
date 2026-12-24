"""Traffic infrastructure models with PostGIS geometry support."""

from typing import Optional
from sqlalchemy import Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.database.types import GeometryType


class City(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "cities"

    name: Mapped[str] = mapped_column(String(120), nullable=False)
    country: Mapped[str] = mapped_column(String(100), nullable=False)
    boundary: Mapped[Optional[str]] = mapped_column(
        GeometryType("POLYGON", 4326), nullable=True
    )


class Zone(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "zones"

    city_id: Mapped[str] = mapped_column(
        ForeignKey("cities.id", ondelete="CASCADE"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    zone_type: Mapped[str] = mapped_column(String(64), default="urban", nullable=False)
    boundary: Mapped[Optional[str]] = mapped_column(
        GeometryType("POLYGON", 4326), nullable=True
    )


class Road(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "roads"

    city_id: Mapped[str] = mapped_column(
        ForeignKey("cities.id", ondelete="CASCADE"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    road_class: Mapped[str] = mapped_column(String(64), default="arterial", nullable=False)
    geometry: Mapped[Optional[str]] = mapped_column(
        GeometryType("LINESTRING", 4326), nullable=True
    )


class RoadSegment(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "road_segments"

    road_id: Mapped[str] = mapped_column(
        ForeignKey("roads.id", ondelete="CASCADE"), nullable=False, index=True
    )
    zone_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("zones.id", ondelete="SET NULL"), nullable=True, index=True
    )
    segment_code: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    length_meters: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    lanes: Mapped[int] = mapped_column(Integer, nullable=False, default=2)
    speed_limit_kmh: Mapped[float] = mapped_column(Float, nullable=False, default=50.0)
    geometry: Mapped[Optional[str]] = mapped_column(
        GeometryType("LINESTRING", 4326), nullable=True
    )


class Intersection(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "intersections"

    city_id: Mapped[str] = mapped_column(
        ForeignKey("cities.id", ondelete="CASCADE"), nullable=False, index=True
    )
    zone_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("zones.id", ondelete="SET NULL"), nullable=True, index=True
    )
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    intersection_type: Mapped[str] = mapped_column(
        String(64), default="signalized", nullable=False
    )
    location: Mapped[Optional[str]] = mapped_column(
        GeometryType("POINT", 4326), nullable=True
    )


class TrafficSignal(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "traffic_signals"

    intersection_id: Mapped[str] = mapped_column(
        ForeignKey("intersections.id", ondelete="CASCADE"), nullable=False, index=True
    )
    signal_code: Mapped[str] = mapped_column(String(64), nullable=False)
    control_mode: Mapped[str] = mapped_column(
        String(64), default="fixed", nullable=False
    )  # fixed, actuated, rl_ppo
    phases_count: Mapped[int] = mapped_column(Integer, default=4, nullable=False)


class MonitoringLocation(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "monitoring_locations"

    city_id: Mapped[str] = mapped_column(
        ForeignKey("cities.id", ondelete="CASCADE"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    location_type: Mapped[str] = mapped_column(String(64), nullable=False)
    location: Mapped[Optional[str]] = mapped_column(
        GeometryType("POINT", 4326), nullable=True
    )


class TransportTerminal(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "transport_terminals"

    city_id: Mapped[str] = mapped_column(
        ForeignKey("cities.id", ondelete="CASCADE"), nullable=False, index=True
    )
    organization_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("organizations.id", ondelete="SET NULL"), nullable=True, index=True
    )
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    terminal_type: Mapped[str] = mapped_column(
        String(64), default="bus", nullable=False
    )  # bus, rail, freight, highway_toll
    location: Mapped[Optional[str]] = mapped_column(
        GeometryType("POINT", 4326), nullable=True
    )
