"""Modular FastAPI routers for all EcoTwin v1 API groups."""

from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.ai.environmental_intelligence.interface import (
    EnvironmentalIntelligenceInput,
    EnvironmentalIntelligenceOutput,
)
from app.ai.environmental_intelligence.service import BaselineEnvironmentalIntelligenceModel
from app.ai.traffic_intelligence.interface import (
    RLStepInput,
    RLStepOutput,
    RouteOptimizationInput,
    RouteOptimizationOutput,
    TrafficIntelligenceInput,
    TrafficIntelligenceOutput,
)
from app.ai.traffic_intelligence.service import BaselineTrafficIntelligenceModel
from app.database.session import get_db
from app.models import (
    City,
    DataSource,
    EmissionEstimate,
    Organization,
    SimulationScenario,
    SubscriptionPlan,
    TrafficObservation,
    TrafficPrediction,
    User,
)
from app.schemas.api import PaginatedResponse
from app.schemas.contracts import GeoJSONFeatureCollection

auth_router = APIRouter(prefix="/auth", tags=["Auth"])
users_router = APIRouter(prefix="/users", tags=["Users"])
organizations_router = APIRouter(prefix="/organizations", tags=["Organizations"])
sources_router = APIRouter(prefix="/sources", tags=["Data Sources"])
traffic_router = APIRouter(prefix="/traffic", tags=["Traffic"])
infrastructure_router = APIRouter(prefix="/infrastructure", tags=["Infrastructure"])
model1_router = APIRouter(prefix="/model-1", tags=["Model 1 - Traffic Intelligence"])
model2_router = APIRouter(prefix="/model-2", tags=["Model 2 - Environmental Intelligence"])
simulations_router = APIRouter(prefix="/simulations", tags=["Simulations"])
analytics_router = APIRouter(prefix="/analytics", tags=["Analytics"])
reports_router = APIRouter(prefix="/reports", tags=["Reports"])
subscriptions_router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@auth_router.get("/status")
def auth_status() -> dict:
    return {"auth": "ready", "scheme": "bearer_jwt"}


@users_router.get("", response_model=PaginatedResponse[dict])
def list_users(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> PaginatedResponse[dict]:
    total = db.query(User).count()
    rows = db.query(User).offset(offset).limit(limit).all()
    return PaginatedResponse(
        items=[{"id": r.id, "email": r.email, "full_name": r.full_name} for r in rows],
        total=total,
        limit=limit,
        offset=offset,
    )


@organizations_router.get("", response_model=PaginatedResponse[dict])
def list_organizations(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> PaginatedResponse[dict]:
    total = db.query(Organization).count()
    rows = db.query(Organization).offset(offset).limit(limit).all()
    return PaginatedResponse(
        items=[{"id": r.id, "name": r.name, "slug": r.slug, "org_type": r.org_type} for r in rows],
        total=total,
        limit=limit,
        offset=offset,
    )


@sources_router.get("", response_model=PaginatedResponse[dict])
def list_sources(
    organization_id: Optional[str] = None,
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> PaginatedResponse[dict]:
    q = db.query(DataSource)
    if organization_id:
        q = q.filter(DataSource.organization_id == organization_id)
    total = q.count()
    rows = q.offset(offset).limit(limit).all()
    return PaginatedResponse(
        items=[
            {
                "id": r.id,
                "organization_id": r.organization_id,
                "source_name": r.source_name,
                "source_type": r.source_type,
                "status": r.status,
            }
            for r in rows
        ],
        total=total,
        limit=limit,
        offset=offset,
    )


@traffic_router.get("/observations", response_model=PaginatedResponse[dict])
def list_traffic_observations(
    organization_id: Optional[str] = None,
    observation_status: Optional[str] = None,
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> PaginatedResponse[dict]:
    q = db.query(TrafficObservation)
    if organization_id:
        q = q.filter(TrafficObservation.organization_id == organization_id)
    if observation_status:
        q = q.filter(TrafficObservation.observation_status == observation_status)
    total = q.count()
    rows = q.offset(offset).limit(limit).all()
    return PaginatedResponse(
        items=[
            {
                "id": r.id,
                "source_id": r.source_id,
                "vehicle_count": r.vehicle_count,
                "average_speed": r.average_speed,
                "observation_status": r.observation_status,
                "observed_at": r.observed_at.isoformat(),
            }
            for r in rows
        ],
        total=total,
        limit=limit,
        offset=offset,
    )


@infrastructure_router.get("/cities", response_model=PaginatedResponse[dict])
def list_cities(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> PaginatedResponse[dict]:
    total = db.query(City).count()
    rows = db.query(City).offset(offset).limit(limit).all()
    return PaginatedResponse(
        items=[{"id": r.id, "name": r.name, "country": r.country} for r in rows],
        total=total,
        limit=limit,
        offset=offset,
    )


@model1_router.get("/predictions", response_model=PaginatedResponse[dict])
def list_model1_predictions(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> PaginatedResponse[dict]:
    total = db.query(TrafficPrediction).count()
    rows = db.query(TrafficPrediction).offset(offset).limit(limit).all()
    return PaginatedResponse(
        items=[
            {
                "id": r.id,
                "model_version": r.model_version,
                "predicted_speed_kmh": r.predicted_speed_kmh,
                "confidence_score": r.confidence_score,
            }
            for r in rows
        ],
        total=total,
        limit=limit,
        offset=offset,
    )


@model1_router.post("/predict", response_model=TrafficIntelligenceOutput)
def run_model1_prediction(payload: TrafficIntelligenceInput) -> TrafficIntelligenceOutput:
    return BaselineTrafficIntelligenceModel().predict_traffic(payload)


@model1_router.post("/route", response_model=RouteOptimizationOutput)
def run_model1_route(payload: RouteOptimizationInput) -> RouteOptimizationOutput:
    return BaselineTrafficIntelligenceModel().optimize_route(payload)


@model1_router.post("/rl-action", response_model=RLStepOutput)
def run_model1_rl_action(payload: RLStepInput) -> RLStepOutput:
    return BaselineTrafficIntelligenceModel().select_rl_action(payload)


@model2_router.get("/emissions", response_model=PaginatedResponse[dict])
def list_model2_emissions(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> PaginatedResponse[dict]:
    total = db.query(EmissionEstimate).count()
    rows = db.query(EmissionEstimate).offset(offset).limit(limit).all()
    return PaginatedResponse(
        items=[
            {
                "id": r.id,
                "model_version": r.model_version,
                "co2_grams": r.co2_grams,
                "nox_grams": r.nox_grams,
                "methodology": r.methodology,
            }
            for r in rows
        ],
        total=total,
        limit=limit,
        offset=offset,
    )


@model2_router.post("/estimate", response_model=EnvironmentalIntelligenceOutput)
def run_model2_estimate(
    payload: EnvironmentalIntelligenceInput,
) -> EnvironmentalIntelligenceOutput:
    return BaselineEnvironmentalIntelligenceModel().estimate_emissions(payload)


@simulations_router.get("/scenarios", response_model=PaginatedResponse[dict])
def list_scenarios(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> PaginatedResponse[dict]:
    total = db.query(SimulationScenario).count()
    rows = db.query(SimulationScenario).offset(offset).limit(limit).all()
    return PaginatedResponse(
        items=[{"id": r.id, "name": r.name, "organization_id": r.organization_id} for r in rows],
        total=total,
        limit=limit,
        offset=offset,
    )


@analytics_router.get("/geojson/congestion", response_model=GeoJSONFeatureCollection)
def congestion_geojson() -> GeoJSONFeatureCollection:
    """Frontend-ready GeoJSON FeatureCollection for Deck.gl / MapLibre 3D layers."""
    return GeoJSONFeatureCollection(features=[])


@analytics_router.get("/pipeline/status")
def pipeline_status() -> dict:
    """Return 8-stage EcoTwin data engineering pipeline health status."""
    stages = [
        "Traffic APIs / Cameras / IoT",
        "Data Ingestion (JSON/CSV/GeoJSON)",
        "Validation & Cleaning",
        "UTC & Metric Normalization",
        "Geographical Map Matching",
        "Feature Engineering",
        "PostgreSQL / PostGIS Storage",
        "AI Models & WebSocket Stream",
    ]
    return {"status": "healthy", "stages": [{"name": s, "state": "healthy"} for s in stages]}


@reports_router.get("")
def list_reports() -> dict:
    return {"items": [], "total": 0}


@subscriptions_router.get("/plans", response_model=PaginatedResponse[dict])
def list_subscription_plans(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
) -> PaginatedResponse[dict]:
    total = db.query(SubscriptionPlan).count()
    rows = db.query(SubscriptionPlan).offset(offset).limit(limit).all()
    return PaginatedResponse(
        items=[
            {
                "id": r.id,
                "name": r.name,
                "tier_code": r.tier_code,
                "monthly_price_usd": r.monthly_price_usd,
            }
            for r in rows
        ],
        total=total,
        limit=limit,
        offset=offset,
    )
