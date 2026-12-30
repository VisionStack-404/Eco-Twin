"""Model 2 baseline service: Environmental Intelligence & COPERT-style Emission Estimation."""

import time
from app.ai.environmental_intelligence.interface import (
    EmissionEstimateResult,
    EnvironmentalIntelligenceInput,
    EnvironmentalIntelligenceModelInterface,
    EnvironmentalIntelligenceOutput,
    HotspotDetectionResult,
)


class BaselineEnvironmentalIntelligenceModel(EnvironmentalIntelligenceModelInterface):
    """Deterministic baseline implementation of Model 2 consuming Model 1 traffic features."""

    @property
    def model_version(self) -> str:
        return "1.0.0-copert"

    def estimate_emissions(
        self, payload: EnvironmentalIntelligenceInput
    ) -> EnvironmentalIntelligenceOutput:
        start = time.perf_counter()
        count = payload.vehicle_count if payload.vehicle_count is not None else 50
        speed = payload.average_speed_kmh if payload.average_speed_kmh is not None else 35.0

        congestion_factor = 1.4 if speed < 25 else 1.0
        co2 = round(count * 1.85 * congestion_factor, 2)
        nox = round(count * 0.42 * congestion_factor, 2)
        pm25 = round(count * 0.031 * congestion_factor, 3)
        pm10 = round(count * 0.052 * congestion_factor, 3)

        risk = "high" if co2 > 180 else "moderate" if co2 > 110 else "low"
        hotspots = (
            [
                HotspotDetectionResult(
                    latitude=17.4435,
                    longitude=78.3772,
                    pollutant="CO2",
                    severity=risk,
                )
            ]
            if risk in ("high", "moderate")
            else []
        )

        elapsed = round((time.perf_counter() - start) * 1000, 3)
        return EnvironmentalIntelligenceOutput(
            model_version=self.model_version,
            estimates=EmissionEstimateResult(
                co2_grams=co2,
                nox_grams=nox,
                pm25_grams=pm25,
                pm10_grams=pm10,
                unit="g/km",
                methodology="COPERT-v5-baseline",
            ),
            risk_level=risk,
            hotspots=hotspots,
            confidence_score=0.84,
            execution_time_ms=elapsed,
        )
