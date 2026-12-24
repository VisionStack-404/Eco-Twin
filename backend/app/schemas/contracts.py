"""Standardized Pydantic v2 data contracts for EcoTwin."""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, ConfigDict, Field, field_validator


class SourceType(str, Enum):
    GOVERNMENT_API = "government_api"
    EXTERNAL_SENSOR = "external_sensor"
    EXTERNAL_API = "external_api"
    TERMINAL = "terminal"
    DATASET_UPLOAD = "dataset_upload"
    SUMO_TRACI = "sumo_traci"


class DataStatus(str, Enum):
    OBSERVED = "observed"
    ESTIMATED = "estimated"
    SIMULATED = "simulated"


class UnitSystem(str, Enum):
    METRIC = "metric"
    IMPERIAL = "imperial"


class VehicleClass(str, Enum):
    PASSENGER_CAR = "passenger_car"
    MOTORCYCLE = "motorcycle"
    BUS = "bus"
    TRUCK = "truck"
    EV = "ev"
    UNKNOWN = "unknown"


class LocationSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    latitude: float = Field(..., ge=-90.0, le=90.0)
    longitude: float = Field(..., ge=-180.0, le=180.0)


class TrafficMetricsSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    vehicle_count: Optional[int] = Field(default=None, ge=0)
    vehicle_class: Optional[VehicleClass] = None
    average_speed: Optional[float] = Field(default=None, ge=0.0)
    queue_length: Optional[float] = Field(default=None, ge=0.0)
    waiting_time: Optional[float] = Field(default=None, ge=0.0)
    turning_direction: Optional[Literal["left", "right", "through", "u_turn"]] = None
    incident_type: Optional[str] = None


class EnvironmentMetricsSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    co2: Optional[float] = Field(default=None, ge=0.0)
    nox: Optional[float] = Field(default=None, ge=0.0)
    pm25: Optional[float] = Field(default=None, ge=0.0)
    pm10: Optional[float] = Field(default=None, ge=0.0)


class ObservationMetadataSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    source_type: SourceType
    data_status: DataStatus
    confidence: Optional[float] = Field(default=None, ge=0.0, le=1.0)
    timestamp: datetime
    unit_system: UnitSystem = UnitSystem.METRIC


class UnifiedObservationContract(BaseModel):
    """Canonical observation contract shared by external sources and SUMO/TraCI."""

    model_config = ConfigDict(extra="forbid")

    source_id: str = Field(..., min_length=1, max_length=64)
    organization_id: str = Field(..., min_length=1, max_length=64)
    road_segment_id: Optional[str] = None
    intersection_id: Optional[str] = None
    location: LocationSchema
    traffic: TrafficMetricsSchema = Field(default_factory=TrafficMetricsSchema)
    environment: EnvironmentMetricsSchema = Field(default_factory=EnvironmentMetricsSchema)
    metadata: ObservationMetadataSchema

    @field_validator("source_id", "organization_id")
    @classmethod
    def strip_non_empty(cls, v: str) -> str:
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("Identifier cannot be blank")
        return cleaned


class GeoJSONGeometry(BaseModel):
    type: Literal["Point", "LineString", "Polygon"]
    coordinates: Any


class GeoJSONFeature(BaseModel):
    type: Literal["Feature"] = "Feature"
    geometry: GeoJSONGeometry
    properties: Dict[str, Any] = Field(default_factory=dict)


class GeoJSONFeatureCollection(BaseModel):
    type: Literal["FeatureCollection"] = "FeatureCollection"
    features: List[GeoJSONFeature] = Field(default_factory=list)
