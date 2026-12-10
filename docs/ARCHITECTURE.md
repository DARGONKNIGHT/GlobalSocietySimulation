# Architecture

## Layers
1. World clock and event scheduler: timezone-aware time, deterministic event ordering, seeded randomness.
2. World state: canonical state, versioned snapshots, event log.
3. Macro layer: countries, regions, demographic and economic aggregates, public institutions.
4. Meso layer: firms, agencies, parties, civil-society groups, markets, communities.
5. Micro layer: player and selected NPCs with goals, beliefs, memory, relationships, and plans.
6. Information layer: source, audience, reach, trust, delay, distortion, and agent-specific beliefs.
7. Persistence layer: event sourcing plus periodic snapshots.

## Event contract
Each event should include a unique ID, simulation timestamp, event type, actor/entity IDs, preconditions, causal parent IDs, state changes, information exposure, uncertainty/confidence, and provenance classification.

Provenance classifications:
- real_observation
- synthetic_initialization
- simulated_event

## Milestones
- M0: deterministic clock, scheduler, rules and CLI.
- M1: serialization, snapshots, event schema and validation.
- M2: agent state, goals, bounded knowledge and decision interface.
- M3: relationships, organizations and population cohorts.
- M4: macroeconomic and political subsystems.
- M5: information propagation and causal event graphs.
- M6: calibration, tests, reproducible long-run runs.
