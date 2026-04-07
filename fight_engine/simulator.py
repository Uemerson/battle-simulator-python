"""Fight simulation engine."""

import secrets
from datetime import datetime, timedelta
from typing import Any, Dict, List

from .models import Fighter, RoundConfig


def get_round_starter():
    """Randomly decides who starts the round: player or enemy."""
    return secrets.choice(["player", "enemy"])


def calculate_damage(attacker: Fighter, defender: Fighter):
    """Calculate final damage using formulas."""
    defense = 0
    base_damage = 0

    if attacker.type_damage == "physical":
        defense = defender.physical_defense
        base_damage = attacker.physical_attack
    else:
        defense = defender.magical_defense
        base_damage = attacker.magical_attack

    final_damage = base_damage * (100 / (100 + defense))

    miss_chance = defender.luck
    miss_roll = (secrets.randbits(53) / (1 << 53)) * 100
    is_miss = False
    is_critical = False

    if miss_roll < miss_chance:
        final_damage = 0
        is_miss = True

    critical_roll = (secrets.randbits(53) / (1 << 53)) * 100
    if critical_roll < attacker.luck:
        final_damage *= 1.5
        is_critical = True

    return int(final_damage), is_miss, is_critical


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

    for r in rounds:
        round_turn = get_round_starter()
        round_number = r.round_number
        round_fighter = r.fighter

        while round_fighter.health_points > 0 and player.health_points > 0:

            current_time += timedelta(seconds=action_interval)
            damage = 0

            if round_turn == "player":
                damage, is_miss, is_critical = calculate_damage(
                    player, round_fighter
                )
                round_fighter.health_points = max(
                    round_fighter.health_points - damage, 0
                )
            else:
                damage, is_miss, is_critical = calculate_damage(
                    round_fighter, player
                )
                player.health_points = max(player.health_points - damage, 0)

            events.append(
                {
                    "timestamp": current_time,
                    "round": round_number,
                    "round_turn": round_turn,
                    "action": "attack",
                    "total_damage": damage,
                    "player_hp": player.health_points,
                    "enemy_hp": round_fighter.health_points,
                    "is_miss": is_miss,
                    "is_critical": is_critical,
                    "player_experience": player.current_experience,
                    "player_level": player.level,
                }
            )

            # Increase player's experience if enemy is defeated
            if round_fighter.health_points <= 0:
                player.current_experience += round_fighter.drop_experience

            if round_fighter.health_points <= 0 or player.health_points <= 0:
                break

            round_turn = "enemy" if round_turn == "player" else "player"

        # Round end event
        current_time += timedelta(seconds=1)
        events.append(
            {
                "timestamp": current_time,
                "action": "round_end",
            }
        )

        # Check if player is defeated
        if player.health_points <= 0:
            break

        current_time += timedelta(seconds=1)
        events.append(
            {
                "timestamp": current_time,
                "action": "looking_for_next_enemy",
            }
        )

        # End of round wait
        current_time += timedelta(seconds=r.wait_after_finish)

        events.append(
            {
                "timestamp": current_time,
                "action": "found_next_enemy",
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
