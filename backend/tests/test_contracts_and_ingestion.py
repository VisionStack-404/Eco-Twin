"""Tests for Pydantic contracts, ingestion adapters, validation, and normalization."""

from datetime import datetime, timezone
import pytest
from pydantic import ValidationError as PydanticValidationError

from app.core.exceptions import DuplicateObservationError, ValidationError
from app.ingestion.adapters.ingestion_adapters import (
    ingest_csv_text,
    ingest_geojson_collection,
    ingest_json_payload,
)
from app.ingestion.normalizers.observation_normalizer import normalize_observation
from app.ingestion.validators.observation_validator import validate_observation
from app.schemas.contracts import UnifiedObservationContract
from app.simulation.traci_adapter import traci_snapshot_to_contract


SAMPLE_PAYLOAD = {
    "source_id": "SRC-001",
    "organization_id": "ORG-001",
    "location": {"latitude": 17.385, "longitude": 78.486},
    "traffic": {"vehicle_count": 120, "average_speed": 32.5, "queue_length": 18, "waiting_time": 45},
    "environment": {"co2": None, "nox": None, "pm25": None, "pm10": None},
    "metadata": {
        "source_type": "external_sensor",
        "data_status": "observed",
        "confidence": 0.95,
        "timestamp": "2026-12-24T10:00:00Z",
        "unit_system": "metric",
    },
}


def test_json_contract_and_missing_values_preserved() -> None:
    obs = ingest_json_payload(SAMPLE_PAYLOAD)
    assert obs.environment.co2 is None
    assert obs.traffic.vehicle_count == 120


def test_invalid_coordinates_rejected() -> None:
    bad = dict(SAMPLE_PAYLOAD)
    bad["location"] = {"latitude": 99.0, "longitude": 78.486}
    with pytest.raises(PydanticValidationError):
        UnifiedObservationContract.model_validate(bad)


def test_null_island_rejected() -> None:
    bad = dict(SAMPLE_PAYLOAD)
    bad["location"] = {"latitude": 0.0, "longitude": 0.0}
    obs = ingest_json_payload(bad)
    with pytest.raises(ValidationError):
        validate_observation(obs)


def test_duplicate_detection() -> None:
    obs = normalize_observation(ingest_json_payload(SAMPLE_PAYLOAD))
    seen: set[str] = set()
    validate_observation(obs, seen)
    with pytest.raises(DuplicateObservationError):
        validate_observation(obs, seen)


def test_imperial_to_metric_normalization() -> None:
    imp = dict(SAMPLE_PAYLOAD)
    imp["metadata"] = {
        "source_type": "external_sensor",
        "data_status": "observed",
        "confidence": 0.9,
        "timestamp": "2026-12-24T10:00:00+05:30",
        "unit_system": "imperial",
    }
    imp["traffic"] = {"vehicle_count": 50, "average_speed": 60.0, "queue_length": 100.0}
    obs = normalize_observation(ingest_json_payload(imp))
    assert obs.metadata.unit_system.value == "metric"
    assert obs.metadata.timestamp.tzinfo == timezone.utc
    assert obs.traffic.average_speed == pytest.approx(96.56, rel=1e-2)
    assert obs.traffic.queue_length == pytest.approx(30.48, rel=1e-2)


def test_csv_ingestion() -> None:
    csv_text = (
        "source_id,organization_id,latitude,longitude,vehicle_count,average_speed,timestamp\n"
        "SRC-1,ORG-1,17.385,78.486,80,40.0,2026-12-24T10:00:00Z\n"
    )
    items = ingest_csv_text(csv_text)
    assert len(items) == 1
    assert items[0].traffic.queue_length is None


def test_geojson_ingestion() -> None:
    fc = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "geometry": {"type": "Point", "coordinates": [78.486, 17.385]},
                "properties": {
                    "source_id": "SRC-GEO-1",
                    "organization_id": "ORG-1",
                    "traffic": {"vehicle_count": 10},
                    "metadata": {
                        "source_type": "external_sensor",
                        "data_status": "observed",
                        "timestamp": "2026-12-24T10:00:00Z",
                    },
                },
            }
        ],
    }
    items = ingest_geojson_collection(fc)
    assert len(items) == 1
    assert items[0].location.latitude == 17.385


def test_traci_adapter_produces_simulated_contract() -> None:
    obs = traci_snapshot_to_contract(
        source_id="SUMO-1",
        organization_id="ORG-1",
        latitude=17.385,
        longitude=78.486,
        vehicle_count=25,
        average_speed_kmh=44.0,
        timestamp=datetime(2026, 12, 24, 10, 0, tzinfo=timezone.utc),
    )
    assert obs.metadata.data_status.value == "simulated"
    assert obs.metadata.source_type.value == "sumo_traci"
