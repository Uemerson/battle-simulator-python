"""Fight simulation engine."""

import secrets
from datetime import datetime, timedelta
from typing import Any, Dict, List

from .models import Fighter, RoundConfig


def get_round_starter():
    """Randomly decides who starts the round: player or monster."""
    return secrets.choice(["player", "monster"])


def simulate_full_fight(
    player: Fighter, rounds: List[RoundConfig]
) -> List[Dict[str, Any]]:
    """
    Simulates a full fight given a player and a list of round configurations.
    Returns a list of fight events with timestamps.
    """

    start_time = datetime.now()
    events: List[Dict[str, Any]] = [
        {
            "timestamp": start_time,
            "action": "fight_start",
        }
    ]
    current_time = start_time
    action_interval = 1  # seconds between actions
    player_hp = player.hp

    for r in rounds:
        round_turn = get_round_starter()
        round_number = r.round_number
        monster_hp = r.monster_hp

        while monster_hp > 0 and player_hp > 0:

            current_time += timedelta(seconds=action_interval)

            if round_turn == "player":
                monster_hp = max(monster_hp - player.attack, 0)
            else:
                player_hp = max(player_hp - r.monster_attack, 0)

            events.append(
                {
                    "timestamp": current_time,
                    "round": round_number,
                    "round_turn": round_turn,
                    "action": "attack",
                    "value": (
                        player.attack
                        if round_turn == "player"
                        else r.monster_attack
                    ),
                    "player_hp": player_hp,
                    "monster_hp": monster_hp,
                }
            )
            if monster_hp <= 0 or player_hp <= 0:
                break

            round_turn = "monster" if round_turn == "player" else "player"

        # Round end event
        events.append(
            {
                "timestamp": current_time,
                "action": "round_end",
            }
        )

        # Check if player is defeated
        if player_hp <= 0:
            break

        current_time += timedelta(seconds=1)
        events.append(
            {
                "timestamp": current_time,
                "action": "looking_for_next_monster",
            }
        )

        # End of round wait
        current_time += timedelta(seconds=r.wait_after_finish)

        events.append(
            {
                "timestamp": current_time,
                "action": "found_next_monster",
            }
        )

    current_time += timedelta(seconds=1)
    events.append(
        {
            "timestamp": current_time,
            "action": "fight_end",
        }
    )

    return events
