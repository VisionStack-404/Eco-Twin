"""SUMO / TraCI simulation runner for EcoTwin & Gymnasium RL integration."""

import os
from pathlib import Path
from typing import Dict, List

SUMO_DIR = Path(__file__).resolve().parent / "sumo"
DEFAULT_SUMOCFG = SUMO_DIR / "simulation.sumocfg"

INTERSECTION_ID = "INT_01"
TRAFFIC_LIGHT_ID = "TLS_01"
DIRECTION_LANES: Dict[str, str] = {
    "North": "N_in_0",
    "South": "S_in_0",
    "East": "E_in_0",
    "West": "W_in_0",
}

# Phase indices matching network.net.xml <tlLogic id="TLS_01">
SIGNAL_PHASES: Dict[int, str] = {
    0: "NS_GREEN (GGrr, 30s)",
    1: "NS_YELLOW (yyrr, 4s)",
    2: "EW_GREEN (rrGG, 30s)",
    3: "EW_YELLOW (rryy, 4s)",
}


def start_sumo(gui: bool = False, sumocfg: Path = DEFAULT_SUMOCFG) -> None:
    """Start SUMO/SUMO-GUI and connect via TraCI."""
    import traci  # type: ignore

    sumo_binary = "sumo-gui" if gui else "sumo"
    sumo_home = os.environ.get("SUMO_HOME")
    if sumo_home:
        sumo_binary = str(Path(sumo_home) / "bin" / sumo_binary)

    traci.start([sumo_binary, "-c", str(sumocfg), "--no-step-log", "true"])


def get_rl_observation() -> List[float]:
    """Return [N_halting, S_halting, E_halting, W_halting, current_phase] for Gymnasium."""
    import traci  # type: ignore

    counts = [
        float(traci.lane.getLastStepHaltingNumber(lane_id))
        for lane_id in DIRECTION_LANES.values()
    ]
    phase = float(traci.trafficlight.getPhase(TRAFFIC_LIGHT_ID))
    return counts + [phase]


def apply_rl_action(phase_index: int) -> None:
    """Set traffic light phase on TLS_01 (0=NS_GREEN, 1=NS_YELLOW, 2=EW_GREEN, 3=EW_YELLOW)."""
    import traci  # type: ignore

    if phase_index not in SIGNAL_PHASES:
        raise ValueError(f"Invalid phase_index {phase_index}; expected {list(SIGNAL_PHASES)}")
    traci.trafficlight.setPhase(TRAFFIC_LIGHT_ID, phase_index)


def stop_sumo() -> None:
    """Close active TraCI connection."""
    import traci  # type: ignore

    traci.close()
