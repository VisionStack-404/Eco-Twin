
import gymnasium as gym
import numpy as np
from gymnasium import spaces


class EcoTwinEnv(gym.Env):
    """
    Single-intersection EcoTwin Gymnasium environment.

    Uses an adapter to obtain traffic measurements.
    The initial adapter is a mock, not a real SUMO connection.
    """

    metadata = {"render_modes": []}

    DIRECTIONS = ("north", "south", "east", "west")

    OBSERVATION_FEATURES = (
        "vehicle_count",
        "queue_length",
        "waiting_time",
        "co2",
    )

    ACTION_MEANINGS = {
        0: "north_south_green",
        1: "east_west_green",
    }

    OBSERVATION_SIZE = len(DIRECTIONS) * len(OBSERVATION_FEATURES)

    # Provisional normalization limits.
    # These must be reviewed against actual SUMO data.
    NORMALIZATION_LIMITS = {
        "vehicle_count": 30.0,
        "queue_length": 30.0,
        "waiting_time": 300.0,
        "co2": 5000.0,
    }

    def __init__(self, adapter, max_episode_steps=100):
        super().__init__()

        if max_episode_steps <= 0:
            raise ValueError("max_episode_steps must be positive")

        self.adapter = adapter
        self.max_episode_steps = max_episode_steps

        # Episode tracking.
        self.current_step = 0
        self.episode_return = 0.0
        self.episode_done = False

        # Action 0: North-South green.
        # Action 1: East-West green.
        self.action_space = spaces.Discrete(2)

        # Four directions x four normalized traffic features.
        self.observation_space = spaces.Box(
            low=np.zeros(self.OBSERVATION_SIZE, dtype=np.float32),
            high=np.ones(self.OBSERVATION_SIZE, dtype=np.float32),
            dtype=np.float32,
        )

    def _get_observation(self, metrics):
        """Convert traffic metrics into a normalized observation vector."""

        if not isinstance(metrics, dict):
            raise ValueError("Traffic metrics must be a dictionary.")

        values = []

        for direction in self.DIRECTIONS:
            if direction not in metrics:
                raise ValueError(f"Missing traffic direction: {direction}")

            approach = metrics[direction]

            for feature in self.OBSERVATION_FEATURES:
                if feature not in approach:
                    raise ValueError(
                        f"Missing {feature} measurement for {direction}"
                    )

                raw_value = float(approach[feature])

                if not np.isfinite(raw_value) or raw_value < 0:
                    raise ValueError(
                        f"Invalid {feature} measurement for {direction}"
                    )

                limit = self.NORMALIZATION_LIMITS[feature]

                normalized = np.clip(
                    raw_value / limit,
                    0.0,
                    1.0,
                )

                values.append(normalized)

        observation = np.asarray(values, dtype=np.float32)

        if not self.observation_space.contains(observation):
            raise ValueError(
                "Generated observation is outside observation space."
            )

        return observation

    def _calculate_reward(self, observation):
        """
        Calculate reward using waiting time, queue and CO2 penalties.

        Lower traffic congestion, waiting time and emissions
        result in a higher reward (closer to zero).
        """

        queue_penalty = float(np.mean(observation[1::4]))
        waiting_penalty = float(np.mean(observation[2::4]))
        co2_penalty = float(np.mean(observation[3::4]))

        weighted_waiting_penalty = 0.4 * waiting_penalty
        weighted_queue_penalty = 0.3 * queue_penalty
        weighted_co2_penalty = 0.3 * co2_penalty

        reward = -(
            weighted_waiting_penalty
            + weighted_queue_penalty
            + weighted_co2_penalty
        )

        components = {
            "waiting_penalty": waiting_penalty,
            "queue_penalty": queue_penalty,
            "co2_penalty": co2_penalty,
            "weighted_waiting_penalty": weighted_waiting_penalty,
            "weighted_queue_penalty": weighted_queue_penalty,
            "weighted_co2_penalty": weighted_co2_penalty,
        }

        return float(reward), components

    def reset(self, seed=None, options=None):
        """Reset the environment and return the initial observation."""

        super().reset(seed=seed)

        self.current_step = 0
        self.episode_return = 0.0
        self.episode_done = False

        metrics = self.adapter.reset(seed=seed)
        observation = self._get_observation(metrics)

        info = {
            "step": self.current_step,
            "traffic_metrics": metrics,
            "episode_return": self.episode_return,
            "episode_done": self.episode_done,
        }

        return observation, info

    def step(self, action):
        """Apply a traffic-light action and advance the simulation."""

        if self.episode_done:
            raise RuntimeError(
                "Episode has finished. Call reset() before stepping again."
            )

        if not self.action_space.contains(action):
            raise ValueError(
                f"Invalid traffic-light action: {action}"
            )

        selected_action = int(action)

        metrics = self.adapter.advance(selected_action)
        observation = self._get_observation(metrics)

        reward, reward_components = self._calculate_reward(observation)

        self.current_step += 1
        self.episode_return += reward

        # Fixed-length episode: horizon reached means truncation.
        terminated = False
        truncated = self.current_step >= self.max_episode_steps

        self.episode_done = terminated or truncated

        info = {
            "step": self.current_step,
            "selected_action": selected_action,
            "action_meaning": self.ACTION_MEANINGS[selected_action],
            "traffic_metrics": metrics,
            "reward_components": reward_components,
            "episode_return": self.episode_return,
            "episode_done": self.episode_done,
        }

        return observation, reward, terminated, truncated, info

    def close(self):
        """Close the underlying traffic simulator adapter."""

        self.adapter.close()
