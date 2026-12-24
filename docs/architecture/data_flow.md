# EcoTwin Data Flow

```mermaid
sequenceDiagram
    participant S as Data Source / SUMO TraCI
    participant A as Ingestion Adapter
    participant V as Validator & Normalizer
    participant DB as PostgreSQL + PostGIS
    participant AI as Model 1 & Model 2
    participant WS as FastAPI / WebSocket

    S->>A: Raw JSON / CSV / GeoJSON / TraCI Step
    A->>V: UnifiedObservationContract
    V->>V: Reject invalid coords, normalize UTC & metric, compute dedup_hash
    V->>DB: Persist TrafficObservation (observed | estimated | simulated)
    DB->>AI: Trigger parallel inference
    AI->>DB: Store TrafficPrediction & EmissionEstimate
    AI->>WS: Broadcast real-time GeoJSON updates
```
