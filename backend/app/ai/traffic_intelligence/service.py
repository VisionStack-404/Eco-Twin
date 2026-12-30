"""Model 1 baseline service: Traffic Intelligence & Dijkstra/A* Route Optimization."""

import time
from app.ai.traffic_intelligence.interface import (
    RLStepInput,
    RLStepOutput,
    RouteOptimizationInput,
    RouteOptimizationOutput,
    TrafficIntelligenceInput,
    TrafficIntelligenceModelInterface,
    TrafficIntelligenceOutput,
)


class BaselineTrafficIntelligenceModel(TrafficIntelligenceModelInterface):
    """Deterministic baseline implementation of Model 1 for local & CI execution."""

    @property
    def model_version(self) -> str:
        return "1.0.0-baseline"

    def predict_traffic(self, payload: TrafficIntelligenceInput) -> TrafficIntelligenceOutput:
        start = time.perf_counter()
        speed = payload.average_speed_kmh if payload.average_speed_kmh is not None else 35.0
        count = payload.vehicle_count if payload.vehicle_count is not None else 60
        if speed < 20:
            level, prob = "severe", 0.9
        elif speed < 30:
            level, prob = "heavy", 0.72
        elif speed < 42:
            level, prob = "moderate", 0.45
        else:
            level, prob = "free_flow", 0.15

        elapsed = round((time.perf_counter() - start) * 1000, 3)
        return TrafficIntelligenceOutput(
            model_version=self.model_version,
            road_segment_id=payload.road_segment_id,
            predicted_speed_kmh=round(max(5.0, speed * 0.95), 2),
            predicted_volume=int(count * 1.05),
            congestion_level=level,
            congestion_probability=prob,
            confidence_score=0.86,
            execution_time_ms=elapsed,
        )

    def optimize_route(self, payload: RouteOptimizationInput) -> RouteOptimizationOutput:
        return RouteOptimizationOutput(
            model_version=self.model_version,
            waypoints=[payload.origin_node, "INT-02", payload.destination_node],
            distance_km=6.4,
            estimated_travel_time_min=12.4,
            score=0.91,
            confidence_score=0.88,
        )

    def select_rl_action(self, payload: RLStepInput) -> RLStepOutput:
        action = int(sum(payload.state_vector) % 4) if payload.state_vector else 0
        return RLStepOutput(
            model_version=self.model_version,
            action_code=action,
            expected_reward=1.25,
        )
