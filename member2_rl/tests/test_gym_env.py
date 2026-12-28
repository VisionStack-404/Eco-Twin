
import gymnasium as gym
import numpy as np
import pytest

from member2_rl.environment.gym_env import EcoTwinEnv
from member2_rl.environment.mock_adapter import MockTrafficAdapter


@pytest.fixture
def env():
    environment = EcoTwinEnv(
        adapter=MockTrafficAdapter(),
        max_episode_steps=10,
    )
    yield environment
    environment.close()


def make_metrics(value=0.0):
    """Create valid traffic metrics for all four directions."""

    return {
        direction: {
            "vehicle_count": value,
            "queue_length": value,
            "waiting_time": value,
            "co2": value,
        }
        for direction in EcoTwinEnv.DIRECTIONS
    }


# --------------------------------------------------
# Observation space tests
# --------------------------------------------------

def test_reset_observation(env):
    observation, info = env.reset(seed=42)

    assert observation.shape == (16,)
    assert observation.dtype == np.float32
    assert env.observation_space.contains(observation)
    assert "traffic_metrics" in info


def test_observation_space_definition(env):
    assert isinstance(env.observation_space, gym.spaces.Box)
    assert env.observation_space.shape == (16,)
    assert env.observation_space.dtype == np.float32

    assert np.all(env.observation_space.low == 0.0)
    assert np.all(env.observation_space.high == 1.0)


def test_observation_normalization(env):
    metrics = make_metrics(value=15.0)

    observation = env._get_observation(metrics)

    # All features should be normalized and remain within [0, 1].
    assert observation.shape == (16,)
    assert observation.dtype == np.float32
    assert np.all(observation >= 0.0)
    assert np.all(observation <= 1.0)

    # 15 / 30 = 0.5 for vehicle count and queue length.
    assert observation[0] == pytest.approx(0.5)
    assert observation[1] == pytest.approx(0.5)

    # 15 / 300 = 0.05 for waiting time.
    assert observation[2] == pytest.approx(0.05)

    # 15 / 5000 = 0.003 for CO2.
    assert observation[3] == pytest.approx(0.003)


def test_observation_values_are_clipped(env):
    metrics = make_metrics(value=10000.0)

    observation = env._get_observation(metrics)

    assert np.all(observation == 1.0)
    assert env.observation_space.contains(observation)


def test_invalid_observation_data_is_rejected(env):
    metrics = make_metrics(value=10.0)
    metrics["north"]["queue_length"] = -5.0

    with pytest.raises(ValueError):
        env._get_observation(metrics)


def test_missing_direction_is_rejected(env):
    metrics = make_metrics(value=10.0)
    del metrics["north"]

    with pytest.raises(ValueError):
        env._get_observation(metrics)


def test_missing_feature_is_rejected(env):
    metrics = make_metrics(value=10.0)
    del metrics["north"]["vehicle_count"]

    with pytest.raises(ValueError):
        env._get_observation(metrics)


# --------------------------------------------------
# Action space tests
# --------------------------------------------------

def test_action_space(env):
    assert isinstance(env.action_space, gym.spaces.Discrete)
    assert env.action_space.n == 2


def test_step_returns_valid_values(env):
    env.reset(seed=42)

    observation, reward, terminated, truncated, info = env.step(0)

    assert observation.shape == (16,)
    assert env.observation_space.contains(observation)
    assert isinstance(reward, float)
    assert np.isfinite(reward)
    assert isinstance(terminated, bool)
    assert isinstance(truncated, bool)
    assert "reward_components" in info
    assert info["selected_action"] == 0
    assert info["action_meaning"] == "north_south_green"


def test_invalid_action_is_rejected(env):
    env.reset(seed=42)

    with pytest.raises(ValueError):
        env.step(2)

    with pytest.raises(ValueError):
        env.step(-1)


# --------------------------------------------------
# Reward calculation tests
# --------------------------------------------------

def test_reward_calculation(env):
    observation = np.zeros(16, dtype=np.float32)

    # Feature positions:
    # vehicle_count = 0, queue_length = 1,
    # waiting_time = 2, CO2 = 3, repeated per direction.
    observation[1::4] = 0.5
    observation[2::4] = 0.25
    observation[3::4] = 0.75

    reward, components = env._calculate_reward(observation)

    expected_reward = -(
        0.4 * 0.25
        + 0.3 * 0.5
        + 0.3 * 0.75
    )

    assert reward == pytest.approx(expected_reward)

    assert components["waiting_penalty"] == pytest.approx(0.25)
    assert components["queue_penalty"] == pytest.approx(0.5)
    assert components["co2_penalty"] == pytest.approx(0.75)

    assert components["weighted_waiting_penalty"] == pytest.approx(0.1)
    assert components["weighted_queue_penalty"] == pytest.approx(0.15)
    assert components["weighted_co2_penalty"] == pytest.approx(0.225)


def test_reward_is_finite(env):
    observation = np.zeros(16, dtype=np.float32)

    reward, components = env._calculate_reward(observation)

    assert np.isfinite(reward)
    assert reward == pytest.approx(0.0)
    assert all(np.isfinite(value) for value in components.values())


# --------------------------------------------------
# Episode management tests
# --------------------------------------------------

def test_episode_truncation(env):
    env.reset(seed=42)

    for _ in range(9):
        _, _, terminated, truncated, _ = env.step(0)
        assert not terminated
        assert not truncated

    _, _, terminated, truncated, info = env.step(0)

    assert not terminated
    assert truncated
    assert info["episode_done"] is True


def test_cumulative_episode_reward(env):
    env.reset(seed=42)

    total_reward = 0.0

    for _ in range(3):
        _, reward, _, _, info = env.step(0)
        total_reward += reward

    assert info["episode_return"] == pytest.approx(total_reward)
    assert env.episode_return == pytest.approx(total_reward)


def test_reset_restarts_episode(env):
    env.reset(seed=42)

    for _ in range(5):
        env.step(0)

    observation, info = env.reset(seed=42)

    assert env.current_step == 0
    assert env.episode_return == 0.0
    assert env.episode_done is False
    assert observation.shape == (16,)
    assert info["step"] == 0
    assert info["episode_return"] == 0.0
    assert info["episode_done"] is False


def test_step_after_episode_completion_is_rejected(env):
    env.reset(seed=42)

    for _ in range(10):
        _, _, _, truncated, _ = env.step(0)

    assert truncated is True

    with pytest.raises(RuntimeError):
        env.step(1)


# --------------------------------------------------
# Gymnasium compatibility test
# --------------------------------------------------

def test_gymnasium_environment_checker(env):
    from gymnasium.utils.env_checker import check_env

    check_env(env, skip_render_check=True)
