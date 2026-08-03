# Asteroids 2026

A classic Asteroids-style arcade game written in Python with [pygame](https://www.pygame.org/). Pilot a ship, blast rocks that split into smaller pieces, and survive as long as you can.

## Features

- Vector-drawn ship, shots, and asteroids
- Asteroids spawn from screen edges and split into smaller rocks when hit
- Score and health HUD
- Damage i-frames after taking a hit
- Optional JSONL game-state / event logging for debugging

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- pygame 2.6.1

## Setup

### With uv

```bash
git clone https://github.com/SscottK/asteroids-2026.git
cd asteroids-2026
uv sync
```

### With pip

```bash
git clone https://github.com/SscottK/asteroids-2026.git
cd asteroids-2026
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install pygame==2.6.1
```

## Run

```bash
uv run main.py
# or
python main.py
```

## Controls

| Key | Action |
|-----|--------|
| `W` | Thrust forward |
| `S` | Thrust backward |
| `A` | Rotate left |
| `D` | Rotate right |
| `Space` | Shoot |

## Scoring

Destroying asteroids awards points by size:

| Size | Radius | Points |
|------|--------|--------|
| Large | 60 | 20 |
| Medium | 40 | 50 |
| Small | 20 | 100 |

You start with 100 health. Colliding with an asteroid deals 10 damage (with a short cooldown). The game ends when health reaches 0.

## Project structure

```
asteroids-2026/
├── main.py            # Game loop, collisions, HUD
├── player.py          # Ship movement, shooting, health
├── asteroid.py        # Asteroid drawing, movement, splitting
├── asteroidfield.py   # Edge spawning of new asteroids
├── shot.py            # Player projectiles
├── circleshape.py     # Shared base class + circle collision
├── constants.py       # Screen size, speeds, radii, etc.
├── logger.py          # Writes game_state.jsonl / game_events.jsonl
├── pyproject.toml
└── uv.lock
```

## Logging

During play, the game can write:

- `game_state.jsonl` — periodic snapshots of sprite groups (first ~16 seconds)
- `game_events.jsonl` — hits, splits, and point awards

Both files are gitignored.

## License

No license file is included yet. Add one if you want others to reuse or contribute to this project.
