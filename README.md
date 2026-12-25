# 🌱 EcoTwin
### AI-Powered Urban Traffic Simulation & Environmental Optimization Platform

<p align="center">
  <strong>Simulate Traffic. Predict Pollution. Optimize Urban Mobility.</strong>
</p>

<p align="center">
  Artificial Intelligence | Digital Twin | Traffic Simulation | Reinforcement Learning | Environmental Intelligence
</p>

---

# 1. Project Introduction

EcoTwin is a simulation-based digital twin platform designed to analyze urban traffic conditions and understand their environmental impact.

The platform creates a virtual urban environment containing roads, vehicles, intersections and traffic signals. It simulates vehicle movement, traffic congestion, waiting times and estimated environmental emissions.

By integrating traffic simulation, environmental modelling and reinforcement learning, EcoTwin explores intelligent approaches to traffic signal optimization and pollution reduction.

The system operates entirely in a virtual environment without requiring physical cameras, sensors, traffic lights or other hardware infrastructure.

### Project Objective

To develop an intelligent simulation platform that can:

- Simulate realistic urban traffic conditions.
- Monitor vehicle movement and traffic congestion.
- Estimate vehicle emissions and pollution levels.
- Analyze environmental impacts of traffic.
- Optimize traffic signal decisions using AI.
- Compare conventional and intelligent traffic management strategies.

---

# 2. Problem Statement

Urban traffic congestion contributes to increased vehicle waiting times, fuel consumption and environmental pollution.

Traditional traffic management approaches often depend on predefined signal timings and limited traffic analysis.

These approaches may not adequately respond to changing traffic conditions.

### Challenges

1. Increasing traffic congestion at urban intersections.
2. Unnecessary vehicle waiting times.
3. Increased emissions caused by congested traffic.
4. Inefficient fixed-time traffic signal management.
5. Difficulty evaluating alternative traffic management strategies.
6. Limited understanding of the relationship between traffic flow and environmental pollution.

### Proposed Solution

EcoTwin introduces a virtual simulation environment where traffic conditions can be analyzed and different traffic-control strategies can be evaluated without modifying real-world infrastructure.

---

# 3. System Architecture

```text
                  ECOTWIN PLATFORM
                         |
                         v
              VIRTUAL URBAN ENVIRONMENT
                         |
              +----------+----------+
              |                     |
              v                     v
        ROAD NETWORK           VEHICLE FLOW
              |                     |
              +----------+----------+
                         |
                         v
               SUMO TRAFFIC ENGINE
                         |
                         v
                 TraCI INTERFACE
                         |
             +-----------+-----------+
             |                       |
             v                       v
       TRAFFIC ANALYSIS       EMISSION ANALYSIS
             |                       |
             v                       v
       Vehicle Speed          CO2 / NOx / PM
       Vehicle Count          Emission Estimates
       Queue Length           Pollution Modelling
       Waiting Time                 |
             |                       |
             +-----------+-----------+
                         |
                         v
               AI DECISION ENGINE
                         |
                  PPO / RL AGENT
                         |
                         v
              TRAFFIC SIGNAL CONTROL
                         |
                         v
                SIMULATION UPDATE
                         |
                         v
                 BACKEND SERVICES
                         |
                   FastAPI
                         |
                  WebSockets
                         |
                         v
               REACT DASHBOARD
                         |
                         v
              ENVIRONMENTAL INSIGHTS
```

---

# 4. Technology Stack & Implementation

This section explains the technologies associated with the EcoTwin architecture and their responsibilities.

## 4.1 Programming Languages

| Technology | Purpose |
|---|---|
| Python | Simulation integration, environmental calculations, AI and backend logic. |
| JavaScript | Frontend application development. |
| HTML5 | Dashboard structure. |
| CSS3 | Dashboard styling and responsive layouts. |

## 4.2 Traffic Simulation

### SUMO (Simulation of Urban MObility)

**Purpose:** Microscopic traffic simulation.

SUMO provides the virtual urban environment where vehicles, roads, intersections and traffic signals are simulated.

Used for:

- Creating virtual road networks.
- Generating vehicle traffic.
- Simulating vehicle movement.
- Monitoring traffic congestion.
- Evaluating traffic signal configurations.
- Collecting traffic simulation measurements.

### TraCI (Traffic Control Interface)

**Purpose:** Communication between Python and SUMO.

TraCI allows Python applications to interact with the running traffic simulation.

Used for:

- Retrieving vehicle information.
- Reading vehicle speeds.
- Monitoring traffic density.
- Accessing traffic signal states.
- Updating traffic signal decisions.
- Controlling simulation execution.

## 4.3 Artificial Intelligence & Machine Learning

### Reinforcement Learning

**Purpose:** Intelligent traffic signal optimization.

Reinforcement learning allows an agent to learn traffic-control decisions by interacting with the simulated environment.

The agent observes traffic conditions, selects actions and receives rewards based on the resulting traffic performance.

### Gymnasium

**Purpose:** Reinforcement learning environment interface.

Used to define:

- Observation spaces.
- Action spaces.
- Environment reset.
- Simulation steps.
- Reward calculations.
- Agent-environment interaction.

### Ray RLlib

**Purpose:** Reinforcement learning training framework.

Used in the proposed AI training architecture to support scalable reinforcement learning experiments.

### PPO (Proximal Policy Optimization)

**Purpose:** Traffic signal decision-making.

PPO is the selected reinforcement learning approach for exploring adaptive traffic signal control.

The reward function can consider:

- Average vehicle waiting time.
- Traffic queue length.
- Traffic throughput.
- Estimated vehicle emissions.

DQN can also be evaluated as a comparison algorithm.

## 4.4 Environmental Intelligence

### SUMO Emission Models

**Purpose:** Estimate emissions produced by simulated vehicles.

Environmental measurements can include:

- CO₂ emissions.
- NOx emissions.
- Particulate matter.
- Fuel consumption estimates.

### Python & NumPy

**Purpose:** Environmental data processing and pollution modelling.

Used for:

- Processing simulation measurements.
- Organizing spatial pollution data.
- Calculating environmental indicators.
- Generating pollution distribution grids.

A spatial grid can represent how estimated emissions are distributed across the virtual environment.

Advanced Gaussian plume or CFD modelling can be considered as future extensions rather than assumed existing features.

## 4.5 Backend Development

### FastAPI

**Purpose:** Backend API development.

FastAPI connects the simulation, AI processing and frontend application.

Responsibilities:

- Exposing application endpoints.
- Providing simulation information.
- Processing dashboard requests.
- Connecting frontend and backend services.
- Delivering analytical results.

### WebSockets

**Purpose:** Real-time communication.

WebSockets support continuous communication between the backend and dashboard.

They can be used to transmit:

- Traffic updates.
- Vehicle statistics.
- Signal changes.
- Environmental measurements.
- AI-generated decisions.

## 4.6 Frontend & Visualization

### React.js

**Purpose:** Interactive dashboard development.

React provides the frontend application and user interface.

Dashboard components can include:

- Traffic monitoring.
- Vehicle statistics.
- Signal status.
- Emission analysis.
- AI decision monitoring.
- Simulation controls.

### Deck.gl

**Purpose:** Geospatial data visualization.

Deck.gl can visualize spatial traffic and environmental information.

Used for:

- Virtual road network visualization.
- Vehicle distribution.
- Traffic density.
- Pollution heatmaps.
- Geographic simulation layers.

## 4.7 Database & Spatial Data

### PostgreSQL

**Purpose:** Structured application data storage.

Potentially stores:

- Simulation records.
- Traffic statistics.
- Environmental measurements.
- Experiment results.

### PostGIS

**Purpose:** Spatial database capabilities.

Supports geographic and spatial information associated with road networks and simulation environments.

Database integration is an architectural component to be implemented or validated according to the deployment configuration.

---

# 5. Technology Responsibility Matrix

| Technology | Module | Responsibility |
|---|---|---|
| Python | Core Processing | Application and simulation logic |
| SUMO | Traffic Engine | Virtual traffic simulation |
| TraCI | Simulation Integration | Python-SUMO communication |
| Gymnasium | AI Environment | RL environment definition |
| Ray RLlib | AI Training | Reinforcement learning framework |
| PPO | Decision Engine | Adaptive traffic control |
| NumPy | Environmental Processing | Numerical and spatial calculations |
| FastAPI | Backend | API communication |
| WebSockets | Communication | Live dashboard updates |
| React | Frontend | Interactive dashboard |
| Deck.gl | Visualization | Traffic and pollution visualization |
| PostgreSQL | Database | Structured data storage |
| PostGIS | Spatial Database | Geographic information management |

---

# 6. Core Project Modules

## Module 1: Virtual Traffic Simulation

Creates a virtual city environment containing roads, intersections, vehicles and traffic signals.

Main responsibilities:

- Vehicle generation.
- Vehicle movement.
- Traffic flow simulation.
- Intersection management.
- Congestion analysis.

## Module 2: Traffic Intelligence

Analyzes traffic conditions using simulation-generated information.

Key indicators:

- Vehicle count.
- Average vehicle speed.
- Queue length.
- Waiting time.
- Traffic throughput.

## Module 3: Environmental Intelligence

Evaluates the environmental consequences of simulated traffic.

Key indicators:

- Estimated CO₂ emissions.
- Estimated NOx emissions.
- Particulate emissions.
- Environmental impact.
- Spatial pollution distribution.

## Module 4: AI Decision Engine

Explores intelligent traffic signal optimization using reinforcement learning.

Responsibilities:

- Observe traffic conditions.
- Evaluate available signal actions.
- Calculate reward values.
- Learn adaptive signal strategies.
- Compare AI-based and conventional control.

## Module 5: Backend Integration

Connects simulation, AI, environmental processing and frontend services.

Responsibilities:

- API communication.
- Data processing.
- Simulation state management.
- Real-time updates.

## Module 6: Visualization Dashboard

Provides an interactive interface for understanding simulation results.

Dashboard information:

- Virtual traffic environment.
- Vehicle movement.
- Traffic congestion.
- Signal status.
- Environmental indicators.
- Pollution heatmaps.
- AI performance comparisons.

---

# 7. Data Flow

```text
1. VIRTUAL CITY CONFIGURATION
             |
             v
2. TRAFFIC GENERATION
             |
             v
3. SUMO SIMULATION
             |
             v
4. TRAFFIC DATA EXTRACTION
             |
             v
5. ENVIRONMENTAL DATA ESTIMATION
             |
             v
6. AI AGENT OBSERVATION
             |
             v
7. TRAFFIC SIGNAL ACTION
             |
             v
8. SIMULATION UPDATE
             |
             v
9. BACKEND DATA PROCESSING
             |
             v
10. DASHBOARD VISUALIZATION
             |
             v
11. PERFORMANCE COMPARISON
```

---

# 8. Data Documentation

EcoTwin primarily works with simulation-generated data.

It does not require live sensor or camera feeds.

| Data Category | Information Generated | Purpose |
|---|---|---|
| Vehicle Data | Vehicle ID, speed, position | Vehicle monitoring |
| Traffic Data | Vehicle count, queue length | Congestion analysis |
| Signal Data | Signal phase, signal duration | Signal optimization |
| Emission Data | CO₂, NOx, particulate estimates | Environmental analysis |
| Spatial Data | Road coordinates, locations | Geospatial visualization |
| AI Data | Observations, actions, rewards | Model training |
| Performance Data | Waiting time, throughput | Strategy comparison |

### Data Generation

The virtual traffic environment generates vehicle movement and traffic information.

The simulation engine provides the information required for traffic analysis and emission estimation.

The reinforcement learning environment uses the resulting traffic state to evaluate possible control actions.

### Data Processing

Python processes the collected information and prepares structured results for backend services and visualization.

---

# 9. AI Decision-Making Process

EcoTwin explores reinforcement learning for adaptive traffic signal control.

### Agent Workflow

1. Observe the current traffic conditions.
2. Identify vehicle queues and traffic demand.
3. Evaluate available traffic signal actions.
4. Select an action using the learned policy.
5. Apply the action to the simulation.
6. Calculate the resulting reward.
7. Update the learning process.
8. Repeat the process to improve the traffic-control strategy.

### Reward Function

The reward mechanism can consider multiple objectives.

```text
Reward =
    - Waiting Time
    - Queue Length
    - Emission Penalty
    + Traffic Throughput Benefit
```

The objective is to explore traffic-control strategies that balance traffic efficiency and environmental impact.

---

# 10. Performance Evaluation

EcoTwin can compare conventional traffic management against AI-based traffic signal control.

| Metric | Purpose |
|---|---|
| Average Waiting Time | Measures vehicle delay |
| Average Vehicle Speed | Measures traffic movement |
| Queue Length | Measures congestion |
| Traffic Throughput | Measures vehicles passing through |
| CO₂ Emissions | Estimates carbon emissions |
| NOx Emissions | Estimates nitrogen oxide emissions |
| Particulate Emissions | Estimates particulate emissions |

Performance comparisons should use consistent simulation scenarios, vehicle demand and evaluation periods.

---

# 11. Commercialization Potential

EcoTwin is designed with the potential to evolve into a simulation-based urban mobility intelligence product.

### Potential Customers

- Urban planning organizations.
- Smart city development organizations.
- Traffic management authorities.
- Environmental research institutions.
- Transportation companies.
- Infrastructure planning organizations.

### Potential Business Models

| Model | Description |
|---|---|
| SaaS Platform | Subscription-based simulation access |
| Enterprise Licensing | Customized organizational deployment |
| Simulation Services | Specialized traffic scenario evaluation |
| Analytics Services | Traffic and environmental performance reports |
| API Integration | Integration with external planning systems |

### Commercialization Roadmap

**Phase 1:** Develop and validate the simulation prototype.

**Phase 2:** Evaluate traffic and environmental performance.

**Phase 3:** Conduct pilot demonstrations using representative urban scenarios.

**Phase 4:** Collect feedback from potential industry users.

**Phase 5:** Explore enterprise deployment and commercialization.

---

# 12. Project Limitations & Future Scope

### Current Scope

- Hardware-free virtual traffic simulation.
- Simulation-generated traffic information.
- Model-based environmental estimation.
- AI-driven traffic control experimentation.
- Interactive visualization.

### Future Enhancements

- More realistic urban road networks.
- Advanced reinforcement learning algorithms.
- Improved spatial pollution modelling.
- Integration with external urban datasets.
- Advanced multi-intersection coordination.
- Cloud-based simulation execution.
- Enterprise-level analytics and reporting.

---

# 13. Team Members

Developed collaboratively by:

| Team Member | Responsibility |
|---|---|
| Varun | Team Lead |
| Srushti | Development Team |
| Munja | Development Team |
| Sanju | Development Team |

**Team Vision:** Bringing together engineering, artificial intelligence and environmental intelligence to explore a practical urban mobility solution.

---

# 14. Project Summary

| Category | Details |
|---|---|
| Project Name | EcoTwin |
| Domain | AI & Sustainable Urban Mobility |
| Project Type | Simulation-Based Digital Twin |
| Traffic Engine | SUMO |
| Simulation Interface | TraCI |
| AI Approach | Reinforcement Learning |
| RL Algorithm | PPO |
| AI Framework | Gymnasium / Ray RLlib |
| Backend | FastAPI |
| Communication | WebSockets |
| Frontend | React |
| Visualization | Deck.gl |
| Data Processing | Python / NumPy |
| Database Architecture | PostgreSQL / PostGIS |

---

# 🌱 Our Vision

**EcoTwin — Simulate Smarter. Move Better. Breathe Cleaner.**

We aim to explore how artificial intelligence, digital twin technology and environmental modelling can contribute to more efficient and sustainable urban transportation systems.

---

<p align="center">
  <strong>Built with Innovation. Driven by Intelligence. Designed for Sustainability.</strong>
</p>


---

## Data Architecture & Backend Foundation

EcoTwin's backend data architecture is implemented under `backend/` with shared schemas in `shared/` and technical documentation in `docs/`:

- **Database**: PostgreSQL + PostGIS (with SQLite fallback for unit testing) across 58 normalized tables covering User Management, Data Sources, Traffic Infrastructure, Traffic Observations, Model 1 (Traffic Intelligence & PPO RL), Model 2 (Environmental Intelligence), Simulation Management, Analytics & Reporting, and Subscriptions.
- **Data Contracts & Ingestion**: Standardized Pydantic v2 `UnifiedObservationContract` supporting JSON, CSV, GeoJSON, and SUMO/TraCI adapters with UTC timestamp normalization, metric unit conversion, duplicate detection, and data-quality scoring.
- **API & Real-Time**: FastAPI v1 routers (`/api/v1/*`) and WebSocket streams (`/ws/traffic`, `/ws/environment`).
- **Documentation**: See [System Architecture](docs/architecture/system_architecture.md), [Database Schema](docs/database/database_schema.md), [Data Dictionary](docs/data_dictionary/data_dictionary.md), and [API Contracts](docs/api/api_contracts.md).


---

## Frontend Application & Local Run Guide

- **UI & Design System**: Built with React, TypeScript, and Tailwind CSS (`frontend/`) using EcoTwin's Warm Cream (`#F8F2E8`), Sand (`#E9DCC9`), Forest Green (`#477A35`), Olive Green (`#34451B`), and Dark Brown (`#512A0C`) palette.
- **Role-Based Access Control (RBAC)**: Supports **Employee**, **Data Provider**, and **Client / Stakeholder** portals across 11 interactive screens (Auth, Role Selection, Employee Dashboard, Data Sources, Study Area N/S/E/W, 8-Stage Data Pipeline, Model 1 Traffic AI with Dijkstra/A*, Model 2 Environmental Intelligence, Live 3D/2D City Monitoring, Analytics & Reports, and Client Portal).

### Run Locally
1. **Backend** (from `d:\Eco-twin`):
   ```powershell
   python -m uvicorn app.main:app --app-dir backend --reload --port 8000
   ```
2. **Frontend** (from `d:\Eco-twin\frontend`):
   ```powershell
   npm install
   npm run dev
   ```
   Open `http://127.0.0.1:5173/` in your browser (Swagger API docs at `http://127.0.0.1:8000/docs`).
