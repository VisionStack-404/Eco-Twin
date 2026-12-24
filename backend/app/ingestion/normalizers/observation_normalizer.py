"""Normalization of timestamps (UTC) and units (metric) for EcoTwin."""

from datetime import timezone
from app.schemas.contracts import UnifiedObservationContract, UnitSystem

MPH_TO_KMH = 1.60934
FEET_TO_METERS = 0.3048


def normalize_observation(obs: UnifiedObservationContract) -> UnifiedObservationContract:
    """Normalize timestamps to UTC and convert imperial measurements to metric."""
    normalized = obs.model_copy(deep=True)

    ts = normalized.metadata.timestamp
    if ts.tzinfo is None:
        normalized.metadata.timestamp = ts.replace(tzinfo=timezone.utc)
    else:
        normalized.metadata.timestamp = ts.astimezone(timezone.utc)

    if normalized.metadata.unit_system == UnitSystem.IMPERIAL:
        if normalized.traffic.average_speed is not None:
            normalized.traffic.average_speed = round(
                normalized.traffic.average_speed * MPH_TO_KMH, 3
            )
        if normalized.traffic.queue_length is not None:
            normalized.traffic.queue_length = round(
                normalized.traffic.queue_length * FEET_TO_METERS, 3
            )
        normalized.metadata.unit_system = UnitSystem.METRIC

    return normalized
