"""EcoTwin FastAPI application entrypoint."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.routers.domains import (
    analytics_router,
    auth_router,
    infrastructure_router,
    model1_router,
    model2_router,
    organizations_router,
    reports_router,
    simulations_router,
    sources_router,
    subscriptions_router,
    traffic_router,
    users_router,
)
from app.api.v1.routers.ingestion import router as ingestion_router
from app.config.settings import get_settings
from app.schemas.api import HealthResponse
from app.websocket.manager import ws_router

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="EcoTwin AI-Powered Traffic & Environmental Digital Twin API",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_PREFIX = settings.API_V1_PREFIX

for r in (
    auth_router,
    users_router,
    organizations_router,
    sources_router,
    ingestion_router,
    traffic_router,
    infrastructure_router,
    model1_router,
    model2_router,
    simulations_router,
    analytics_router,
    reports_router,
    subscriptions_router,
):
    app.include_router(r, prefix=API_PREFIX)

app.include_router(ws_router)


@app.get("/health", response_model=HealthResponse, tags=["Health"])
def health_check() -> HealthResponse:
    return HealthResponse(status="ok", service=settings.APP_NAME)
