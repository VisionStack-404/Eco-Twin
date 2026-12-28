\# Week 2 – RL Environment Implementation and Testing Report



\## 1. Overview



During Week 2, the Member 2 Reinforcement Learning environment was implemented using Gymnasium. The objective was to develop a structured environment that can later connect with the SUMO traffic simulator and support reinforcement learning experiments.



A temporary mock traffic adapter was used to develop and validate the environment independently while the actual SUMO integration remains pending.



\## 2. Environment Implementation



The Gymnasium environment is implemented in:



`member2\_rl/environment/gym\_env.py`



The implementation includes:

\- Environment initialization and reset functionality.

\- Observation and action space definitions.

\- Traffic observation normalization.

\- Reward calculation.

\- Episode tracking and termination handling.

\- Input validation and environment closing.



\## 3. Observation Space



The environment uses a 16-dimensional observation vector.



Four traffic features are collected for each of four approaches:



\- North

\- South

\- East

\- West



The features are:

1\. Vehicle count

2\. Queue length

3\. Waiting time

4\. CO2 emissions



The observation space is defined using Gymnasium `Box`, with `float32` values normalized between 0 and 1.



\## 4. Action Space



The action space is defined as `Discrete(2)`.



| Action | Description |

|---|---|

| 0 | North-South green |

| 1 | East-West green |



These actions represent the two provisional traffic signal configurations used by the prototype.



\## 5. Reward Function



The environment uses a negative weighted penalty based on traffic waiting time, queue length, and CO2 emissions.



Reward formula:



`Reward = -(0.4 × Wn + 0.3 × Qn + 0.3 × Cn)`



Where:

\- Wn = normalized waiting time

\- Qn = normalized queue length

\- Cn = normalized CO2 emissions



The environment also returns individual reward components for analysis.



\## 6. Episode Management



The environment implements the Gymnasium `reset()` and `step()` methods.



\- `reset()` initializes a new episode and returns the initial observation and information.

\- `step()` accepts an action and returns observation, reward, terminated, truncated, and information.

\- Cumulative episode reward is tracked.

\- A fixed episode horizon is used, with `truncated=True` when the maximum number of steps is reached.

\- Further steps after episode completion are rejected until reset.



\## 7. Testing and Validation



The test suite is located at:



`member2\_rl/tests/test\_gym\_env.py`



A total of 17 tests passed successfully.



Validation covered:

\- Observation shape and data type.

\- Observation space boundaries.

\- Normalization and clipping.

\- Missing or invalid observation data.

\- Action validation.

\- Step return structure.

\- Reward calculation and reward components.

\- Cumulative episode reward.

\- Episode truncation and reset behavior.

\- Post-completion step rejection.

\- Gymnasium environment checker.



Test command:



`python -m pytest member2\_rl/tests/ -v`



Result: \*\*17 passed\*\*.



\## 8. Random Agent Execution



A random-agent runner was implemented in:



`member2\_rl/run\_random\_agent.py`



The runner was executed for a 50-step episode using the mock traffic adapter.



Observed results:

\- Total steps: 50

\- Total reward: -18.9061

\- Average reward: -0.3781

\- North-South green actions: 21

\- East-West green actions: 29

\- Terminated: False

\- Truncated: True

\- Episode completed: True



These results are a prototype baseline from the mock environment, not results from a real SUMO simulation or a trained reinforcement learning agent.



\## 9. Current Limitations



\- The current traffic adapter is a mock implementation.

\- Actual SUMO and TraCI integration has not yet been completed.

\- Observation feature definitions and normalization values are provisional.

\- Signal phases, timing, lane mapping, and traffic metrics must be aligned with the actual SUMO configuration.

\- PPO training and trained-agent evaluation are not included in this phase.



\## 10. Next Steps



1\. Integrate the RL environment with the actual SUMO traffic simulator through the adapter.

2\. Confirm traffic observations, units, signal phases, and action execution with the simulation configuration.

3\. Validate the environment using real simulation data.

4\. Proceed to PPO agent training and performance evaluation in a later phase.



\## 11. Conclusion



The Week 2 prototype provides a Gymnasium-compatible reinforcement learning environment with defined observation and action spaces, reward calculation, episode management, a random-agent runner, and automated validation tests.



The environment is ready for the next integration stage, where the mock adapter can be replaced or extended with the actual SUMO–TraCI connection.

