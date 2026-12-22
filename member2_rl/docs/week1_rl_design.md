# EcoTwin - Week 1 Reinforcement Learning Design

**Contributor:** Munja
**Role:** Member 2 - Reinforcement Learning
**Project:** EcoTwin - Reinforcement Learning for Urban Carbon Dispersal
**Status:** Provisional design pending SUMO integration

## 1. Objective

Design a Gymnasium-compatible Reinforcement Learning environment
for controlling traffic signals at a single four-way intersection.

The objective is to reduce:
- Vehicle waiting time
- Traffic queue length
- CO2 emissions

The environment will communicate with SUMO through TraCI.

## 2. Proposed Architecture

RL Agent
    |
Gymnasium Environment
    |
TraCI Adapter
    |
SUMO Traffic Simulation

SUMO provides traffic measurements through TraCI.
The environment converts these measurements into observations,
calculates rewards and returns them to the RL agent.

## 3. Environment Configuration

| Parameter | Provisional Configuration |
|---|---|
| Simulator | SUMO |
| Communication | TraCI |
| RL Interface | Gymnasium |
| Intersection | One four-way intersection |
| Approaches | North, South, East, West |
| Planned RL algorithm | PPO |
| Initial action space | Two discrete actions |

## 4. Observation Space

The environment will initially collect four measurements
for each of the four approaches:

1. Vehicle count
2. Queue length
3. Waiting time
4. CO2 emission rate

Total observation features:

4 approaches x 4 features = 16 features.

Observation shape: (16,)

The measurements will be normalized to the range [0, 1]
before being provided to the RL agent.

Actual measurement methods, units, aggregation rules and
normalization limits will be confirmed after receiving
the SUMO network and TraCI interface from Member 1.

## 5. Action Space

A provisional discrete action space with two actions:

- Action 0: North-South green movement.
- Action 1: East-West green movement.

The Gymnasium environment will handle safe signal transitions,
including yellow and all-red phases where required.

The final action mapping depends on the actual SUMO
traffic-light phases.

## 6. Reward Function

The initial reward function is:

R = -(0.4 * Wn + 0.3 * Qn + 0.3 * Cn)

Where:

- Wn = Normalized waiting-time penalty.
- Qn = Normalized queue-length penalty.
- Cn = Normalized CO2 penalty.

The negative reward penalizes congestion and emissions.

The weights are provisional and will be reviewed after
initial environment testing.

## 7. Episode Design

### Reset

The reset function will:

- Start or restart the SUMO simulation.
- Reset the traffic-light state.
- Reset episode metrics and counters.
- Collect the initial observation.
- Return observation and info.

### Step

The step function will:

- Receive the agent's selected action.
- Apply the selected movement using safe signal transitions.
- Advance the SUMO simulation.
- Collect updated traffic measurements.
- Calculate the reward.
- Return observation, reward, terminated, truncated and info.

The initial episode will use a fixed simulation horizon.
Reaching the horizon will set truncated=True.

## 8. Pending Confirmation from Member 1

The following details must be confirmed before final integration:

- Actual intersection and traffic-light ID.
- Lane IDs for all four approaches.
- Available traffic-light phases and legal signal states.
- Vehicle count and queue measurement methods.
- Waiting-time measurement method and units.
- CO2 measurement method and units.
- Simulation step duration and signal action duration.
- SUMO startup, shutdown and reset procedure.

## 9. Week 1 Deliverable

A documented observation-space, action-space, reward-function
and episode design for a single-intersection Gymnasium environment.

This design remains provisional until the actual SUMO
configuration and TraCI interface are confirmed.
