"""Data models for the fight engine."""

from dataclasses import dataclass
from datetime import datetime
from typing import Literal

Actor = Literal["player", "monster"]


@dataclass
class Fighter:
    """A fighter in the fight engine."""

    name: str
    attack: int
    defense_physical: int
    defense_magic: int
    hp: int


@dataclass
class RoundConfig:
    """Configuration for a fight round."""

    round_number: int
    monster_type: str
    monster_hp: int
    monster_attack: int
    monster_def_physical: int
    monster_def_magic: int
    wait_after_finish: int  # seconds


@dataclass
class FightEvent:
    """An event that occurs during a fight."""

    timestamp: datetime
    round: int
    actor: Actor
    action: str
    value: int
    player_hp: int
    monster_hp: int
