"""Deterministic event-driven simulation kernel."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import heapq
import random
from typing import Any, Callable


@dataclass(order=True, frozen=True)
class ScheduledEvent:
    at: datetime
    sequence: int
    kind: str = field(compare=False)
    payload: dict[str, Any] = field(compare=False, default_factory=dict)


@dataclass
class WorldState:
    world_time: datetime
    seed: int
    tick: int = 0
    facts: dict[str, Any] = field(default_factory=dict)
    metrics: dict[str, float] = field(default_factory=dict)
    event_log: list[dict[str, Any]] = field(default_factory=list)


EventHandler = Callable[[WorldState, dict[str, Any], random.Random], None]


class SimulationEngine:
    """Timezone-aware event loop with deterministic ordering and seeded randomness."""

    def __init__(self, state: WorldState) -> None:
        if state.world_time.tzinfo is None:
            raise ValueError("world_time must be timezone-aware")
        self.state = state
        self.rng = random.Random(state.seed)
        self._queue: list[ScheduledEvent] = []
        self._sequence = 0
        self._handlers: dict[str, EventHandler] = {}

    def register_handler(self, kind: str, handler: EventHandler) -> None:
        if kind in self._handlers:
            raise ValueError(f"Handler already registered: {kind}")
        self._handlers[kind] = handler

    def schedule(self, at: datetime, kind: str, payload: dict[str, Any] | None = None) -> None:
        if at.tzinfo is None:
            raise ValueError("Scheduled event time must be timezone-aware")
        if at < self.state.world_time:
            raise ValueError("Cannot schedule an event in the past")
        self._sequence += 1
        heapq.heappush(self._queue, ScheduledEvent(at, self._sequence, kind, payload or {}))

    def advance_to(self, target: datetime) -> int:
        if target.tzinfo is None:
            raise ValueError("Target time must be timezone-aware")
        if target < self.state.world_time:
            raise ValueError("Simulation time cannot move backwards")

        processed = 0
        while self._queue and self._queue[0].at <= target:
            event = heapq.heappop(self._queue)
            self.state.world_time = event.at
            handler = self._handlers.get(event.kind)
            status = "unhandled"
            if handler is not None:
                handler(self.state, event.payload, self.rng)
                status = "processed"
            self.state.event_log.append({
                "time": event.at.isoformat(),
                "kind": event.kind,
                "payload": event.payload,
                "status": status,
            })
            processed += 1

        self.state.world_time = target
        self.state.tick += 1
        return processed


def initial_world(seed: int = 20261210) -> WorldState:
    """Create a neutral baseline; real-world indicators await sourced data ingestion."""
    return WorldState(
        world_time=datetime(2026, 12, 10, 0, 0, tzinfo=timezone.utc),
        seed=seed,
        facts={
            "world_profile": "modern_real_world",
            "simulation_scope": "global",
            "player_role": "ordinary_social_member",
            "simulation_style": "strict_realism",
            "data_status": "baseline_not_yet_ingested",
        },
    )
