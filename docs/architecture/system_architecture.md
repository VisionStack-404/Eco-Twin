# EcoTwin System Architecture

## Overview
EcoTwin is an AI-powered intelligent traffic management and environmental monitoring platform supporting both external observations (government APIs, physical sensors, CSV/JSON/GeoJSON uploads) and SUMO/TraCI simulation data.

## Data Flow Architecture

```mermaid
flowchart TD
    DS["Data Sources (Gov APIs, Sensors, CSV/JSON/GeoJSON, SUMO/TraCI)"] --> ING["Data Ingestion Layer (Adapters)"]
    ING --> VAL["Validation & Normalization (UTC, Metric, Dedup, Quality Score)"]
    VAL --> DB["Central Database (PostgreSQL + PostGIS)"]
    DB --> M1["Model 1: Traffic Intelligence (Predictions, Routing, PPO RL)"]
    DB --> M2["Model 2: Environmental Intelligence (CO2, NOx, PM2.5, PM10, Hotspots)"]
    M1 --> ANA["Analytics & Results Storage"]
    M2 --> ANA
    ANA --> API["FastAPI & WebSocket Services (/api/v1/*, /ws/*)"]
    API --> FE["React 3D Dashboard (Deck.gl / MapLibre)"]
```
