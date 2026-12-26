import numpy as np


class MockTrafficAdapter:
    """
    Temporary traffic simulator for Gymnasium development.
    This is NOT a real SUMO/TraCI connection.
    """

    DIRECTIONS = ("north", "south", "east", "west")

    action_values = (0, 1)

    def __init__(self):
        self.rng = np.random.default_rng()
        self.traffic = {}

    def reset(self, seed=None):
        if seed is not None:
            self.rng = np.random.default_rng(seed)

        self.traffic = {}

        for direction in self.DIRECTIONS:
            vehicles = int(self.rng.integers(5, 16))
            self.traffic[direction] = {
                "vehicle_count": vehicles,
                "queue_length": int(self.rng.integers(1, vehicles + 1)),
                "waiting_time": float(self.rng.uniform(5, 40)),
                "co2": float(vehicles * self.rng.uniform(150, 300)),
            }

        return self.get_metrics()

    
    def advance(self, action):
        """
        Action 0: North-South green.
        Action 1: East-West green.

        Simulates vehicle arrivals, departures, queue changes,
        waiting-time changes and approximate CO2 emissions.
        """

        if not isinstance(action, (int, np.integer)) or isinstance(action, bool):
            raise ValueError("Action must be integer 0 or 1.")

        if action not in self.action_values:
            raise ValueError("Invalid action. Use 0 or 1.")

        green_directions = (
            ("north", "south") if action == 0
            else ("east", "west")
        )

        for direction in self.DIRECTIONS:
            traffic = self.traffic[direction]
            is_green = direction in green_directions

            # Simulate new vehicles arriving.
            arrivals = int(self.rng.integers(0, 3))
            traffic["vehicle_count"] += arrivals

            if is_green:
                # Green signal allows queued vehicles to move.
                departures = int(self.rng.integers(1, 4))
                traffic["queue_length"] = max(
                    0, traffic["queue_length"] - departures
                )

                traffic["waiting_time"] = max(
                    0.0, traffic["waiting_time"] - 2.0
                )
            else:
                # Red signal increases congestion and waiting time.
                traffic["queue_length"] += arrivals + int(
                    self.rng.integers(0, 2)
                )
                traffic["waiting_time"] += float(
                    self.rng.uniform(2, 5)
                )

            # Keep queue length within the vehicle count.
            traffic["queue_length"] = min(
                traffic["queue_length"],
                traffic["vehicle_count"]
            )

            # Approximate CO2 using vehicle count and idling traffic.
            traffic["co2"] = (
                traffic["vehicle_count"] * 180.0
                + traffic["queue_length"] * 50.0
            )

        return self.get_metrics()


    def get_metrics(self):
        return {
            direction: values.copy()
            for direction, values in self.traffic.items()
        }

    def close(self):
        """Placeholder for closing a future SUMO connection."""
        pass
