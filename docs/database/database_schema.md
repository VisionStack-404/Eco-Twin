# EcoTwin Database Schema

## Entity Relationship Overview

```mermaid
erDiagram
    organizations ||--o{ organization_members : has
    users ||--o{ organization_members : belongs_to
    roles ||--o{ organization_members : assigns
    organizations ||--o{ data_sources : owns
    data_sources ||--o{ traffic_observations : produces
    organizations ||--o{ traffic_observations : isolates
    cities ||--o{ zones : contains
    cities ||--o{ roads : contains
    roads ||--o{ road_segments : splits_into
    cities ||--o{ intersections : contains
    intersections ||--o{ traffic_signals : controls
    traffic_observations ||--o{ emission_estimates : informs
    simulation_scenarios ||--o{ simulation_runs : executes
```

## Implemented Modules (58 Tables)
- **User Management**: `users`, `organizations`, `organization_members`, `roles`, `permissions`, `user_sessions`
- **Data Sources**: `data_sources`, `source_credentials_metadata`, `ingestion_jobs`, `ingestion_logs`, `data_uploads`, `source_health_status`
- **Infrastructure**: `cities`, `zones`, `roads`, `road_segments`, `intersections`, `traffic_signals`, `monitoring_locations`, `transport_terminals`
- **Traffic Observations**: `traffic_observations`, `vehicle_counts`, `vehicle_classifications`, `vehicle_speed_records`, `traffic_queue_records`, `turning_movements`, `traffic_incidents`, `signal_observations`
- **Model 1**: `traffic_predictions`, `route_candidates`, `optimized_routes`, `dynamic_rerouting`, `traffic_congestion_predictions`, `reinforcement_learning_states`, `reinforcement_learning_actions`, `reinforcement_learning_rewards`, `model_1_execution_logs`
- **Model 2**: `emission_observations`, `emission_estimates`, `pollution_hotspots`, `environmental_predictions`, `monitoring_recommendations`, `environmental_model_logs`
- **Simulation**: `simulation_scenarios`, `simulation_runs`, `simulation_vehicles`, `simulation_intersections`, `simulation_events`, `simulation_metrics`
- **Analytics**: `analytics_results`, `traffic_reports`, `environmental_reports`, `organization_reports`, `dashboard_metrics`, `report_exports`
- **Subscriptions**: `subscription_plans`, `organization_subscriptions`, `payment_transactions`, `billing_records`, `invoices`
