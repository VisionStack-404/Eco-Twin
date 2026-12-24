"""Database model and schema integrity tests."""

from datetime import datetime, timezone
from sqlalchemy.orm import Session

from app.database.base import Base
from app.models import DataSource, Organization, TrafficObservation


def test_all_tables_registered() -> None:
    assert len(Base.metadata.tables) >= 50
    for required in (
        "users",
        "organizations",
        "data_sources",
        "traffic_observations",
        "traffic_predictions",
        "emission_observations",
        "emission_estimates",
        "simulation_scenarios",
        "analytics_results",
        "subscription_plans",
    ):
        assert required in Base.metadata.tables


def test_organization_and_observation_persistence(db_session: Session) -> None:
    org = Organization(name="Hyderabad Traffic Authority", slug="hyd-traffic", org_type="government")
    db_session.add(org)
    db_session.flush()

    src = DataSource(
        organization_id=org.id,
        source_name="Sensor-01",
        source_type="external_sensor",
        connection_type="rest",
        data_format="json",
    )
    db_session.add(src)
    db_session.flush()

    obs = TrafficObservation(
        source_id=src.id,
        organization_id=org.id,
        vehicle_count=42,
        average_speed=36.5,
        observed_at=datetime(2026, 12, 24, 10, 0, tzinfo=timezone.utc),
        observation_status="observed",
    )
    db_session.add(obs)
    db_session.commit()

    fetched = db_session.query(TrafficObservation).filter_by(organization_id=org.id).one()
    assert fetched.vehicle_count == 42
    assert fetched.observation_status == "observed"
