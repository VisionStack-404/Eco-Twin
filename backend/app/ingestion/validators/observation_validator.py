"""Validation, duplicate detection, and data-quality scoring for incoming observations."""

import hashlib
import json
from typing import Set, Tuple

from app.core.exceptions import DuplicateObservationError, ValidationError
from app.schemas.contracts import UnifiedObservationContract


def compute_dedup_hash(obs: UnifiedObservationContract) -> str:
    """Compute deterministic SHA-256 hash for duplicate observation detection."""
    payload = {
        "source_id": obs.source_id,
        "organization_id": obs.organization_id,
        "timestamp": obs.metadata.timestamp.isoformat(),
        "lat": round(obs.location.latitude, 6),
        "lon": round(obs.location.longitude, 6),
        "vehicle_count": obs.traffic.vehicle_count,
        "average_speed": obs.traffic.average_speed,
    }
    raw = json.dumps(payload, sort_keys=True)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def score_data_quality(obs: UnifiedObservationContract) -> Tuple[float, str]:
    """Score observation completeness and confidence without inventing missing readings."""
    traffic_fields = [
        obs.traffic.vehicle_count,
        obs.traffic.average_speed,
        obs.traffic.queue_length,
        obs.traffic.waiting_time,
    ]
    present = sum(1 for v in traffic_fields if v is not None)
    completeness = present / len(traffic_fields)
    confidence = obs.metadata.confidence if obs.metadata.confidence is not None else 0.75
    score = round(0.6 * completeness + 0.4 * confidence, 3)

    if score >= 0.8:
        label = "excellent"
    elif score >= 0.55:
        label = "good"
    elif score >= 0.3:
        label = "fair"
    else:
        label = "poor"
    return score, label


def validate_observation(
    obs: UnifiedObservationContract,
    seen_hashes: Set[str] | None = None,
) -> Tuple[str, float, str]:
    """Validate observation, check duplicates, and return (dedup_hash, quality_score, quality_label)."""
    if obs.location.latitude == 0.0 and obs.location.longitude == 0.0:
        raise ValidationError("Null-island (0.0, 0.0) coordinates rejected")

    dedup_hash = compute_dedup_hash(obs)
    if seen_hashes is not None:
        if dedup_hash in seen_hashes:
            raise DuplicateObservationError(f"Duplicate observation detected: {dedup_hash}")
        seen_hashes.add(dedup_hash)

    score, label = score_data_quality(obs)
    return dedup_hash, score, label
