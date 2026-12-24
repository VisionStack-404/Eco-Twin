"""SUMO / TraCI simulation adapter decoupled from database persistence."""

from datetime import datetime, timezone
from typing import Optional

from app.schemas.contracts import (
    DataStatus,
    LocationSchema,
    ObservationMetadataSchema,
    SourceType,
    TrafficMetricsSchema,
    UnifiedObservationContract,
    UnitSystem,
)


def traci_snapshot_to_contract(
    *,
    source_id: str,
    organization_id: str,
    latitude: float,
    longitude: float,
    vehicle_count: int,
    average_speed_kmh: float,
    queue_length_m: Optional[float] = None,
    waiting_time_s: Optional[float] = None,
    road_segment_id: Optional[str] = None,
    intersection_id: Optional[str] = None,
    timestamp: Optional[datetime] = None,
) -> UnifiedObservationContract:
    """Convert a SUMO/TraCI simulation step into the canonical UnifiedObservationContract."""
    return UnifiedObservationContract(
        source_id=source_id,
        organization_id=organization_id,
        road_segment_id=road_segment_id,
        intersection_id=intersection_id,
        location=LocationSchema(latitude=latitude, longitude=longitude),
        traffic=TrafficMetricsSchema(
            vehicle_count=vehicle_count,
            average_speed=average_speed_kmh,
            queue_length=queue_length_m,
            waiting_time=waiting_time_s,
        ),
        metadata=ObservationMetadataSchema(
            source_type=SourceType.SUMO_TRACI,
            data_status=DataStatus.SIMULATED,
            confidence=1.0,
            timestamp=timestamp or datetime.now(timezone.utc),
            unit_system=UnitSystem.METRIC,
        ),
    )
