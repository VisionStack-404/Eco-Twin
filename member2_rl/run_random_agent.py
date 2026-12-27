
from member2_rl.environment.gym_env import EcoTwinEnv
from member2_rl.environment.mock_adapter import MockTrafficAdapter


EPISODE_STEPS = 50
RANDOM_SEED = 42


def main():
    """Run one episode using randomly selected traffic-light actions."""

    env = EcoTwinEnv(
        adapter=MockTrafficAdapter(),
        max_episode_steps=EPISODE_STEPS,
    )

    try:
        # Set seeds for reproducible random action selection.
        env.action_space.seed(RANDOM_SEED)

        observation, info = env.reset(seed=RANDOM_SEED)

        print("=" * 60)
        print("ECOTWIN - RANDOM AGENT SIMULATION")
        print("=" * 60)

        print("Initial observation shape:", observation.shape)
        print("Initial observation:", observation)
        print("Maximum episode steps:", EPISODE_STEPS)
        print("-" * 60)

        total_reward = 0.0
        episode_steps = 0
        action_counts = {0: 0, 1: 0}

        terminated = False
        truncated = False

        while not (terminated or truncated):
            # Select a random valid traffic-light action.
            action = env.action_space.sample()

            observation, reward, terminated, truncated, info = env.step(
                action
            )

            total_reward += reward
            episode_steps += 1
            action_counts[action] += 1

            action_name = info["action_meaning"]
            reward_components = info["reward_components"]

            print(
                f"Step: {episode_steps:02d} | "
                f"Action: {action} ({action_name}) | "
                f"Reward: {reward:.4f} | "
                f"Episode Return: {info['episode_return']:.4f}"
            )

            print(
                f"  Waiting: {reward_components['waiting_penalty']:.4f} | "
                f"Queue: {reward_components['queue_penalty']:.4f} | "
                f"CO2: {reward_components['co2_penalty']:.4f}"
            )

        print("\n" + "=" * 60)
        print("RANDOM AGENT EPISODE SUMMARY")
        print("=" * 60)

        print("Total steps:", episode_steps)
        print("Total reward:", round(total_reward, 4))
        print("Average reward per step:", round(
            total_reward / episode_steps, 4
        ) if episode_steps else 0.0)

        print("North-South green actions:", action_counts[0])
        print("East-West green actions:", action_counts[1])

        print("Terminated:", terminated)
        print("Truncated:", truncated)
        print("Episode completed:", info["episode_done"])

        print("=" * 60)

    finally:
        # Ensure the adapter is closed even if an error occurs.
        env.close()


if __name__ == "__main__":
    main()
