"""Ingestion adapters for JSON, CSV, GeoJSON, and SUMO/TraCI."""

import csv
import io
import json
from typing import Any, Dict, List

from app.core.exceptions import IngestionError
from app.schemas.contracts import (
    DataStatus,
    GeoJSONFeatureCollection,
    LocationSchema,
    ObservationMetadataSchema,
    SourceType,
    TrafficMetricsSchema,
    UnifiedObservationContract,
    UnitSystem,
)


def ingest_json_payload(payload: Dict[str, Any]) -> UnifiedObservationContract:
    """Parse and validate a single JSON observation payload."""
    try:
        return UnifiedObservationContract.model_validate(payload)
    except Exception as exc:
        raise IngestionError(f"Invalid JSON observation payload: {exc}") from exc


def ingest_csv_text(csv_text: str) -> List[UnifiedObservationContract]:
    """Parse CSV rows into UnifiedObservationContract instances without inventing missing values."""
    reader = csv.DictReader(io.StringIO(csv_text.strip()))
    results: List[UnifiedObservationContract] = []
    for idx, row in enumerate(reader, start=1):
        try:
            obs = UnifiedObservationContract(
                source_id=row["source_id"],
                organization_id=row["organization_id"],
                location=LocationSchema(
                    latitude=float(row["latitude"]),
                    longitude=float(row["longitude"]),
                ),
                traffic=TrafficMetricsSchema(
                    vehicle_count=int(row["vehicle_count"]) if row.get("vehicle_count") else None,
                    average_speed=float(row["average_speed"]) if row.get("average_speed") else None,
                    queue_length=float(row["queue_length"]) if row.get("queue_length") else None,
                    waiting_time=float(row["waiting_time"]) if row.get("waiting_time") else None,
                ),
                metadata=ObservationMetadataSchema(
                    source_type=SourceType(row.get("source_type", "dataset_upload")),
                    data_status=DataStatus(row.get("data_status", "observed")),
                    confidence=float(row["confidence"]) if row.get("confidence") else None,
                    timestamp=row["timestamp"],
                    unit_system=UnitSystem(row.get("unit_system", "metric")),
                ),
            )
            results.append(obs)
        except Exception as exc:
            raise IngestionError(f"CSV row {idx} invalid: {exc}") from exc
    return results


def ingest_geojson_collection(geojson_dict: Dict[str, Any]) -> List[UnifiedObservationContract]:
    """Parse a GeoJSON FeatureCollection of Point features into UnifiedObservationContract."""
    try:
        fc = GeoJSONFeatureCollection.model_validate(geojson_dict)
    except Exception as exc:
        raise IngestionError(f"Invalid GeoJSON FeatureCollection: {exc}") from exc

    results: List[UnifiedObservationContract] = []
    for idx, feature in enumerate(fc.features):
        if feature.geometry.type != "Point":
            raise IngestionError(f"Feature {idx} must be a Point geometry")
        lon, lat = feature.geometry.coordinates[:2]
        props = feature.properties
        payload = {
            "source_id": props["source_id"],
            "organization_id": props["organization_id"],
            "location": {"latitude": lat, "longitude": lon},
            "traffic": props.get("traffic", {}),
            "environment": props.get("environment", {}),
            "metadata": props["metadata"],
        }
        results.append(ingest_json_payload(payload))
    return results
