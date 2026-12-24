"""Model 1: Traffic Intelligence, Route Optimization, and PPO RL integration contracts."""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class TrafficIntelligenceInput(BaseModel):
    organization_id: str
    road_segment_id: str
    observed_at: datetime
    vehicle_count: Optional[int] = None
    average_speed_kmh: Optional[float] = None
    queue_length_m: Optional[float] = None
    waiting_time_s: Optional[float] = None
    horizon_minutes: int = Field(default=15, ge=1, le=240)


class TrafficIntelligenceOutput(BaseModel):
    model_version: str
    road_segment_id: str
    predicted_speed_kmh: float
    predicted_volume: int
    congestion_level: str
    congestion_probability: float = Field(..., ge=0.0, le=1.0)
    confidence_score: float = Field(..., ge=0.0, le=1.0)
    execution_time_ms: float = Field(..., ge=0.0)


class RouteOptimizationInput(BaseModel):
    organization_id: str
    origin_node: str
    destination_node: str
    optimization_objective: str = "multi_factor"


class RouteOptimizationOutput(BaseModel):
    model_version: str
    waypoints: List[str]
    distance_km: float
    estimated_travel_time_min: float
    score: float
    confidence_score: float = Field(..., ge=0.0, le=1.0)


class RLStepInput(BaseModel):
    intersection_id: str
    step_index: int
    state_vector: List[float]


class RLStepOutput(BaseModel):
    model_version: str
    action_code: int
    expected_reward: Optional[float] = None


class TrafficIntelligenceModelInterface(ABC):
    """Abstract interface for Model 1 (Traffic Intelligence & PPO RL)."""

    @property
    @abstractmethod
    def model_version(self) -> str:
        """Return semantic version of the loaded model."""

    @abstractmethod
    def predict_traffic(self, payload: TrafficIntelligenceInput) -> TrafficIntelligenceOutput:
        """Predict traffic speed, volume, and congestion."""

    @abstractmethod
    def optimize_route(self, payload: RouteOptimizationInput) -> RouteOptimizationOutput:
        """Compute multi-factor optimal route."""

    @abstractmethod
    def select_rl_action(self, payload: RLStepInput) -> RLStepOutput:
        """Select traffic signal action using PPO RL policy."""
