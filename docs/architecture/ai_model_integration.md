# AI Model Integration

## Model 1: Traffic Intelligence (`backend/app/ai/traffic_intelligence/interface.py`)
- **Capabilities**: Traffic speed/volume prediction, congestion classification, multi-factor route optimization, dynamic rerouting, PPO reinforcement learning signal control.
- **Contract**: `TrafficIntelligenceModelInterface` (`predict_traffic`, `optimize_route`, `select_rl_action`).
- **Provenance**: Every output records `model_version`, `confidence_score`, and `execution_time_ms`.

## Model 2: Environmental Intelligence (`backend/app/ai/environmental_intelligence/interface.py`)
- **Capabilities**: CO2, NOx, PM2.5, PM10 estimation, pollution hotspot detection, environmental risk assessment.
- **Contract**: `EnvironmentalIntelligenceModelInterface` (`estimate_emissions`).
- **Provenance**: Clearly separates measured `EmissionObservation` from model-estimated `EmissionEstimate` with `methodology` and `model_version`.
