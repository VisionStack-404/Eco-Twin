"""Model 1 (Traffic Intelligence, Route Optimization, PPO RL) database models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin, utc_now


class TrafficPrediction(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "traffic_predictions"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    road_segment_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("road_segments.id", ondelete="SET NULL"), nullable=True, index=True
    )
    model_version: Mapped[str] = mapped_column(String(64), nullable=False)
    input_reference_id: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    predicted_speed_kmh: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    predicted_volume: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    horizon_minutes: Mapped[int] = mapped_column(Integer, default=15, nullable=False)
    confidence_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    execution_time_ms: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    predicted_for: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class RouteCandidate(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "route_candidates"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    origin_node: Mapped[str] = mapped_column(String(120), nullable=False)
    destination_node: Mapped[str] = mapped_column(String(120), nullable=False)
    waypoints_json: Mapped[str] = mapped_column(Text, nullable=False)
    distance_km: Mapped[float] = mapped_column(Float, nullable=False)
    estimated_travel_time_min: Mapped[float] = mapped_column(Float, nullable=False)


class OptimizedRoute(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "optimized_routes"

    candidate_id: Mapped[str] = mapped_column(
        ForeignKey("route_candidates.id", ondelete="CASCADE"), nullable=False, index=True
    )
    model_version: Mapped[str] = mapped_column(String(64), nullable=False)
    optimization_objective: Mapped[str] = mapped_column(
        String(64), default="multi_factor", nullable=False
    )
    score: Mapped[float] = mapped_column(Float, nullable=False)
    confidence_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)


class DynamicRerouting(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "dynamic_rerouting"

    optimized_route_id: Mapped[str] = mapped_column(
        ForeignKey("optimized_routes.id", ondelete="CASCADE"), nullable=False, index=True
    )
    trigger_reason: Mapped[str] = mapped_column(String(120), nullable=False)
    triggered_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, nullable=False
    )


class TrafficCongestionPrediction(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "traffic_congestion_predictions"

    road_segment_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("road_segments.id", ondelete="SET NULL"), nullable=True, index=True
    )
    model_version: Mapped[str] = mapped_column(String(64), nullable=False)
    congestion_level: Mapped[str] = mapped_column(
        String(32), nullable=False
    )  # free_flow, moderate, heavy, severe
    congestion_probability: Mapped[float] = mapped_column(Float, nullable=False)
    confidence_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)


class ReinforcementLearningState(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "reinforcement_learning_states"

    intersection_id: Mapped[Optional[str]] = mapped_column(
        ForeignKey("intersections.id", ondelete="SET NULL"), nullable=True, index=True
    )
    step_index: Mapped[int] = mapped_column(Integer, nullable=False)
    state_vector_json: Mapped[str] = mapped_column(Text, nullable=False)


class ReinforcementLearningAction(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "reinforcement_learning_actions"

    state_id: Mapped[str] = mapped_column(
        ForeignKey("reinforcement_learning_states.id", ondelete="CASCADE"), nullable=False
    )
    action_code: Mapped[int] = mapped_column(Integer, nullable=False)
    model_version: Mapped[str] = mapped_column(String(64), nullable=False)


class ReinforcementLearningReward(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "reinforcement_learning_rewards"

    action_id: Mapped[str] = mapped_column(
        ForeignKey("reinforcement_learning_actions.id", ondelete="CASCADE"), nullable=False
    )
    reward_value: Mapped[float] = mapped_column(Float, nullable=False)
    reward_components_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)


class Model1ExecutionLog(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "model_1_execution_logs"

    model_version: Mapped[str] = mapped_column(String(64), nullable=False)
    task_type: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    execution_time_ms: Mapped[float] = mapped_column(Float, nullable=False)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
