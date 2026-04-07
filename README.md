# Fight Engine

A real-time turn-based combat simulator featuring physical and magical damage types, critical hits, miss mechanics, and luck-based combat.

## Project Structure

```
fight_engine/
├── __init__.py          # Python package
├── models.py            # Data models (Fighter, RoundConfig, FightEvent)
├── simulator.py         # Fight simulation engine with damage calculations
└── status.py            # Functions to get real-time fight status

main.py                 # Main entry point with example usage
fight_simulation.json   # Generated fight log (created after running)
```

## Main Components

### Fighter
Represents a fighter in combat with the following attributes:
- `name`: Fighter's name
- `physical_attack`: Physical attack power
- `magical_attack`: Magical attack power
- `physical_defense`: Physical defense rating
- `magical_defense`: Magical defense rating
- `health_points`: Hit points (HP)
- `luck`: Luck percentage (affects critical hits and miss chance)
- `type_damage`: Attack type (`"physical"` or `"magical"`)

### RoundConfig
Configuration for a combat round:
- `round_number`: Round number
- `fighter`: The monster Fighter for this round
- `wait_after_finish`: Wait time after round completion (seconds)

## How to Use

### Run the Simulator
```bash
python main.py
```

This will:
1. Simulate a complete fight
2. Save the fight log to `fight_simulation.json`
3. Display real-time fight status updates

### Code Example
```python
from fight_engine.models import Fighter, RoundConfig
from fight_engine.simulator import simulate_full_fight
from fight_engine.status import get_fight_status

# Create player
player = Fighter(
    name="player",
    physical_attack=10,
    magical_attack=0,
    physical_defense=20,
    magical_defense=20,
    health_points=100,
    type_damage="physical",
    luck=20,
)

# Define rounds with monsters
rounds = [
    RoundConfig(
        round_number=1,
        fighter=Fighter(
            name="Goblin",
            physical_attack=10,
            magical_attack=0,
            physical_defense=10,
            magical_defense=10,
            health_points=100,
            type_damage="physical",
            luck=0,
        ),
        wait_after_finish=10,
    ),
]

# Simulate fight
events = simulate_full_fight(player, rounds)

# Get current status
status = get_fight_status(events, datetime.now())
print(status)
```

## Combat Mechanics

### Attack Sequence
- Each round starts with a **random turn order** (player or monster)
- Fighters alternate attacks until one reaches 0 HP

### Damage Calculation
The damage formula considers defense rating:
```
damage = base_attack × (100 / (100 + defense))
```
- **Physical attacks** use `physical_attack` vs `physical_defense`
- **Magical attacks** use `magical_attack` vs `magical_defense`

### Luck System
- **Miss Chance**: Defender's luck % determines miss probability
- **Critical Hits**: Attacker's luck % determines critical chance (2× damage)

### Round Flow
1. Random turn assignment
2. Alternating attacks until victory/defeat
3. Round end event
4. "Looking for next monster" phase
5. Configurable wait period
6. "Found next monster" event
7. Next round begins

### HP Management
- HP never goes below 0
- Fight ends when player reaches 0 HP
- Round ends when monster reaches 0 HP

## Fight Status

The `get_fight_status()` function returns the current fight state:
- `action`: Current action (fight_start, attack, round_end, looking_for_next_monster, found_next_monster, fight_end)
- `round`: Current round number (if applicable)
- `round_turn`: Whose turn it is ("player" or "monster")
- `player_hp`: Player's current HP
- `monster_hp`: Monster's current HP
- `total_damage`: Damage dealt in attack events
- `is_miss`: Whether attack missed
- `is_critical`: Whether attack was critical
- `timestamp`: Event timestamp
- `time_until_next_event`: Seconds until next event

## Events

Each event includes:
- `timestamp`: When it occurred
- `action`: Event type (attack, round_end, looking_for_next_monster, found_next_monster, fight_start, fight_end)
- `round`: Round number (for combat events)
- `round_turn`: Active fighter ("player" or "monster")
- `total_damage`: Damage dealt (attack events)
- `player_hp`: Player's HP
- `monster_hp`: Monster's HP
- `is_miss`: Miss flag
- `is_critical`: Critical hit flag

## Requirements

- Python 3.7+
- No external dependencies (uses built-in `secrets` module for randomness)

## Output

The simulator generates `fight_simulation.json` with the complete fight log, including all events, timestamps, and combat details.

## License

MIT
