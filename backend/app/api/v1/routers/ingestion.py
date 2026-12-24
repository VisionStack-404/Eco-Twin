"""Ingestion router for JSON, CSV, and GeoJSON observation payloads."""

from typing import Any, Dict
from fastapi import APIRouter, Body, HTTPException, status

from app.core.exceptions import DuplicateObservationError, IngestionError, ValidationError
from app.ingestion.adapters.ingestion_adapters import (
    ingest_csv_text,
    ingest_geojson_collection,
    ingest_json_payload,
)
from app.ingestion.normalizers.observation_normalizer import normalize_observation
from app.ingestion.validators.observation_validator import validate_observation
from app.schemas.api import IngestionResultResponse

router = APIRouter(prefix="/ingestion", tags=["Ingestion"])

_SEEN_HASHES: set[str] = set()


@router.post("/json", response_model=IngestionResultResponse, status_code=status.HTTP_202_ACCEPTED)
def ingest_json(payload: Dict[str, Any] = Body(...)) -> IngestionResultResponse:
    try:
        obs = normalize_observation(ingest_json_payload(payload))
        dedup_hash, score, _ = validate_observation(obs, _SEEN_HASHES)
        return IngestionResultResponse(
            accepted=1, rejected=0, dedup_hashes=[dedup_hash], quality_scores=[score]
        )
    except DuplicateObservationError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    except (IngestionError, ValidationError) as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc


@router.post("/csv", response_model=IngestionResultResponse, status_code=status.HTTP_202_ACCEPTED)
def ingest_csv(csv_text: str = Body(..., media_type="text/plain")) -> IngestionResultResponse:
    try:
        items = ingest_csv_text(csv_text)
    except IngestionError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc

    hashes, scores, errors = [], [], []
    for item in items:
        try:
            obs = normalize_observation(item)
            h, s, _ = validate_observation(obs, _SEEN_HASHES)
            hashes.append(h)
            scores.append(s)
        except (DuplicateObservationError, ValidationError) as exc:
            errors.append(str(exc))
    return IngestionResultResponse(
        accepted=len(hashes), rejected=len(errors), dedup_hashes=hashes, quality_scores=scores, errors=errors
    )


@router.post("/geojson", response_model=IngestionResultResponse, status_code=status.HTTP_202_ACCEPTED)
def ingest_geojson(geojson: Dict[str, Any] = Body(...)) -> IngestionResultResponse:
    try:
        items = ingest_geojson_collection(geojson)
    except IngestionError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc

    hashes, scores, errors = [], [], []
    for item in items:
        try:
            obs = normalize_observation(item)
            h, s, _ = validate_observation(obs, _SEEN_HASHES)
            hashes.append(h)
            scores.append(s)
        except (DuplicateObservationError, ValidationError) as exc:
            errors.append(str(exc))
    return IngestionResultResponse(
        accepted=len(hashes), rejected=len(errors), dedup_hashes=hashes, quality_scores=scores, errors=errors
    )
