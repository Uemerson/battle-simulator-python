"""Example usage of the fight engine."""

import json
import time
from datetime import datetime

from fight_engine.models import Fighter, RoundConfig
from fight_engine.simulator import simulate_full_fight
from fight_engine.status import get_fight_status

if __name__ == "__main__":
    player = Fighter(
        name="player",
        physical_attack=20,
        magical_attack=0,
        physical_defense=20,
        magical_defense=20,
        health_points=200,
        type_damage="physical",
        luck=20,
    )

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
                drop_experience=100,
            ),
            wait_after_finish=10,
        ),
        RoundConfig(
            round_number=2,
            fighter=Fighter(
                name="Orc",
                physical_attack=0,
                magical_attack=15,
                physical_defense=0,
                magical_defense=10,
                health_points=150,
                type_damage="magical",
                luck=25,
                drop_experience=100,
            ),
            wait_after_finish=10,
        ),
        RoundConfig(
            round_number=3,
            fighter=Fighter(
                name="Human Bandit",
                physical_attack=15,
                magical_attack=0,
                physical_defense=20,
                magical_defense=20,
                health_points=150,
                type_damage="physical",
                luck=30,
                drop_experience=150,
            ),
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
