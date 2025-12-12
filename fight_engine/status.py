"""Functions to get the current status of a simulated fight."""

from datetime import datetime
from typing import Any, Dict, List


def get_fight_status(
    simulated_fight: List[Dict[str, Any]], now: datetime
) -> Dict[str, Any]:
    """
    Returns the current status of a fully simulated fight based on NOW().
    The simulated_fight list must contain events in chronological order:
    {
        "timestamp": datetime,
        "round": int,
        "actor": "player" | "monster",
        "action": "attack",
        "value": int,
        "player_hp": int,
        "monster_hp": int,
    }
    """

    current_event = None

    for event in simulated_fight:
        if event["timestamp"] <= now:
            current_event = {
                **event,
                "timestamp": event["timestamp"].strftime("%Y-%m-%d %H:%M:%S"),
            }

    return current_event
