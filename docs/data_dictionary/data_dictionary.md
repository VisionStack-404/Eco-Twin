# EcoTwin Data Dictionary

| Table | Key Columns | Types | Notes |
|---|---|---|---|
| `organizations` | `id`, `name`, `slug`, `org_type` | `VARCHAR(36)` PK, `VARCHAR` | Multi-tenant isolation |
| `data_sources` | `id`, `organization_id`, `source_type`, `location` | `VARCHAR(36)` PK/FK, `GEOMETRY(POINT,4326)` | External & SUMO sources |
| `traffic_observations` | `id`, `source_id`, `organization_id`, `observation_status`, `dedup_hash` | `VARCHAR(36)` PK/FK, `VARCHAR(32)`, `VARCHAR(64)` | `observed` vs `estimated` vs `simulated` |
| `traffic_predictions` | `id`, `model_version`, `predicted_speed_kmh`, `confidence_score` | `VARCHAR(36)` PK, `FLOAT` | Model 1 outputs |
| `emission_estimates` | `id`, `co2_grams`, `nox_grams`, `pm25_grams`, `pm10_grams`, `methodology` | `VARCHAR(36)` PK, `FLOAT`, `VARCHAR` | Model 2 outputs |
