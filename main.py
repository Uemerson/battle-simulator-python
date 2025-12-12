"""Example usage of the fight engine."""

import json
import time
from datetime import datetime

from fight_engine.models import Fighter, RoundConfig
from fight_engine.simulator import simulate_full_fight
from fight_engine.status import get_fight_status

if __name__ == "__main__":
    player = Fighter(
        name="Hero", attack=10, defense_physical=20, defense_magic=20, hp=100
    )

    rounds = [
        RoundConfig(
            round_number=1,
            monster_type="Goblin",
            monster_hp=100,
            monster_attack=8,
            monster_def_physical=10,
            monster_def_magic=5,
            wait_after_finish=10,
        ),
        RoundConfig(
            round_number=2,
            monster_type="Orc",
            monster_hp=150,
            monster_attack=12,
            monster_def_physical=15,
            monster_def_magic=10,
            wait_after_finish=10,
        ),
    ]

    fight = simulate_full_fight(player, rounds)

    with open("fight_simulation.json", "w", encoding="utf-8") as f:
        json.dump(fight, f, indent=4, default=str)

    for _ in range(300):
        status = get_fight_status(fight, datetime.now())
        if status:
            print(status)

        if status and status["action"] == "fight_end":
            break
        time.sleep(1)
