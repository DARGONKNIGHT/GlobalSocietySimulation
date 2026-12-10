"""Command-line entry point."""
import argparse
from datetime import timedelta

from .engine import SimulationEngine, initial_world


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a GlobalSocietySimulation session.")
    parser.add_argument("--seed", type=int, default=20261210)
    parser.add_argument("--hours", type=int, default=24)
    args = parser.parse_args()
    if args.hours < 0:
        parser.error("--hours must be non-negative")

    state = initial_world(args.seed)
    engine = SimulationEngine(state)
    engine.advance_to(state.world_time + timedelta(hours=args.hours))
    print(f"Simulation time: {state.world_time.isoformat()}")
    print(f"Seed: {state.seed}")
    print(f"Ticks: {state.tick}")
    print(f"Events processed: {len(state.event_log)}")


if __name__ == "__main__":
    main()
