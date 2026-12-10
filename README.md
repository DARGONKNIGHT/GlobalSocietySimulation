# GlobalSocietySimulation

A reproducible, stateful simulation framework for a modern, realistic global society. The player is an ordinary participant, not the center of the world.

## Design principles
- World autonomy: institutions, organizations, groups, and individuals pursue goals independently of the player.
- Bounded knowledge: agents act only on information they plausibly acquired.
- Causal events: randomness introduces uncertainty, not arbitrary plot twists.
- Reproducibility: every run records its seed, simulation timestamp, and version.
- Auditability: state changes are represented as inspectable events.
- Reality boundary: public facts, fictional agents, and simulated future events are distinguished.

## Initial scope
This project does not claim to simulate every person individually. It combines macro-level indicators, meso-level organizations and population cohorts, and selected micro-agents.

## Layout
- src/globalsociety/: simulation package
- docs/: rules and architecture
- tests/: deterministic tests
- data/: local runtime data; do not commit sensitive data

## Quick start
Requires Python 3.11+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
python -m globalsociety --seed 20261210 --hours 24
pytest
```

## Status
Milestone 0: repository scaffold and deterministic simulation kernel.
