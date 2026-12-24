"""Tests for AI model contracts and FastAPI endpoints."""

from datetime import datetime, timezone
from fastapi.testclient import TestClient

from app.ai.environmental_intelligence.interface import (
    EmissionEstimateResult,
    EnvironmentalIntelligenceInput,
    EnvironmentalIntelligenceOutput,
)
from app.ai.traffic_intelligence.interface import (
    TrafficIntelligenceInput,
    TrafficIntelligenceOutput,
)


def test_model_1_and_model_2_contracts() -> None:
    m1_in = TrafficIntelligenceInput(
        organization_id="ORG-1",
        road_segment_id="SEG-1",
        observed_at=datetime(2026, 12, 24, 10, 0, tzinfo=timezone.utc),
        vehicle_count=100,
        average_speed_kmh=35.0,
    )
    m1_out = TrafficIntelligenceOutput(
        model_version="1.0.0",
        road_segment_id=m1_in.road_segment_id,
        predicted_speed_kmh=32.0,
        predicted_volume=110,
        congestion_level="moderate",
        congestion_probability=0.65,
        confidence_score=0.88,
        execution_time_ms=12.4,
    )
    assert m1_out.model_version == "1.0.0"

    m2_in = EnvironmentalIntelligenceInput(
        organization_id="ORG-1",
        observed_at=datetime(2026, 12, 24, 10, 0, tzinfo=timezone.utc),
        vehicle_count=100,
        average_speed_kmh=35.0,
    )
    m2_out = EnvironmentalIntelligenceOutput(
        model_version="1.0.0",
        estimates=EmissionEstimateResult(
            co2_grams=14500.0,
            nox_grams=42.0,
            pm25_grams=3.1,
            pm10_grams=5.2,
            methodology="COPERT-v5",
        ),
        risk_level="moderate",
        confidence_score=0.85,
        execution_time_ms=9.8,
    )
    assert m2_in.vehicle_count == 100
    assert m2_out.estimates.methodology == "COPERT-v5"


def test_api_health_and_endpoints(client: TestClient) -> None:
    assert client.get("/health").status_code == 200
    assert client.get("/api/v1/auth/status").status_code == 200
    assert client.get("/api/v1/traffic/observations").status_code == 200
    assert client.get("/api/v1/analytics/geojson/congestion").json()["type"] == "FeatureCollection"

    resp = client.post(
        "/api/v1/ingestion/json",
        json={
            "source_id": "SRC-API-1",
            "organization_id": "ORG-1",
            "location": {"latitude": 17.385, "longitude": 78.486},
            "traffic": {"vehicle_count": 55, "average_speed": 41.0},
            "metadata": {
                "source_type": "external_sensor",
                "data_status": "observed",
                "confidence": 0.92,
                "timestamp": "2026-12-24T10:00:00Z",
                "unit_system": "metric",
            },
        },
    )
    assert resp.status_code == 202
    assert resp.json()["accepted"] == 1
