"""Model 2: Environmental Intelligence & Emissions estimation contracts."""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class EnvironmentalIntelligenceInput(BaseModel):
    organization_id: str
    road_segment_id: Optional[str] = None
    observed_at: datetime
    vehicle_count: Optional[int] = None
    average_speed_kmh: Optional[float] = None
    vehicle_class_breakdown: Dict[str, int] = Field(default_factory=dict)


class EmissionEstimateResult(BaseModel):
    co2_grams: float = Field(..., ge=0.0)
    nox_grams: float = Field(..., ge=0.0)
    pm25_grams: float = Field(..., ge=0.0)
    pm10_grams: float = Field(..., ge=0.0)
    unit: str = "g/km"
    methodology: str


class HotspotDetectionResult(BaseModel):
    latitude: float = Field(..., ge=-90.0, le=90.0)
    longitude: float = Field(..., ge=-180.0, le=180.0)
    pollutant: str
    severity: str


class EnvironmentalIntelligenceOutput(BaseModel):
    model_version: str
    estimates: EmissionEstimateResult
    risk_level: str
    hotspots: List[HotspotDetectionResult] = Field(default_factory=list)
    confidence_score: float = Field(..., ge=0.0, le=1.0)
    execution_time_ms: float = Field(..., ge=0.0)


class EnvironmentalIntelligenceModelInterface(ABC):
    """Abstract interface for Model 2 (Environmental Intelligence)."""

    @property
    @abstractmethod
    def model_version(self) -> str:
        """Return semantic version of the loaded model."""

    @abstractmethod
    def estimate_emissions(
        self, payload: EnvironmentalIntelligenceInput
    ) -> EnvironmentalIntelligenceOutput:
        """Estimate CO2, NOx, PM2.5, and PM10 from traffic state."""
