from datetime import timedelta

import pytest

from globalsociety.engine import SimulationEngine, initial_world


def test_initial_world_is_timezone_aware_and_global():
    state = initial_world()
    assert state.world_time.tzinfo is not None
    assert state.facts["simulation_scope"] == "global"


def test_events_run_in_time_order_and_are_logged():
    state = initial_world()
    engine = SimulationEngine(state)
    seen = []

    def record(world, payload, rng):
        seen.append(payload["value"])

    engine.register_handler("record", record)
    engine.schedule(state.world_time + timedelta(hours=2), "record", {"value": 2})
    engine.schedule(state.world_time + timedelta(hours=1), "record", {"value": 1})
    engine.advance_to(state.world_time + timedelta(hours=3))
    assert seen == [1, 2]
    assert len(state.event_log) == 2
    assert state.tick == 1


def test_cannot_schedule_in_the_past():
    state = initial_world()
    engine = SimulationEngine(state)
    with pytest.raises(ValueError):
        engine.schedule(state.world_time - timedelta(seconds=1), "noop")


def test_cannot_advance_backwards():
    state = initial_world()
    engine = SimulationEngine(state)
    with pytest.raises(ValueError):
        engine.advance_to(state.world_time - timedelta(seconds=1))
