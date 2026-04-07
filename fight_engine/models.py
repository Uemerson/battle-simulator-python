"""Data models for the fight engine."""

from dataclasses import dataclass
from datetime import datetime
from typing import Literal

TypeDamage = Literal["physical", "magical"]


@dataclass
class Fighter:
    """A fighter in the fight engine."""

    name: str
    __physical_attack: int
    __magical_attack: int
    physical_defense: int
    magical_defense: int
    health_points: int
    luck: float
    type_damage: TypeDamage
    current_experience: int = 0
    __drop_experience: int = 0

    def __init__(
        self,
        name,
        physical_attack: int,
        magical_attack: int,
        physical_defense: int,
        magical_defense: int,
        health_points: int,
        type_damage: TypeDamage,
        luck: float,
        current_experience: int = 0,
        drop_experience: int = 0,
    ):
        self.name = name
        self.__physical_attack = physical_attack
        self.__magical_attack = magical_attack
        self.physical_defense = physical_defense
        self.magical_defense = magical_defense
        self.health_points = health_points
        self.type_damage = type_damage
        self.luck = luck
        self.current_experience = current_experience
        self.__drop_experience = drop_experience

    @property
    def level(self) -> int:
        """
        Calculate the fighter's level based on current experience,
        polynomial scaling.
        """
        return int((self.current_experience / 100) ** 0.8) + 1

    @property
    def physical_attack(self):
        """Calculate physical attack based on level."""
        return self.__physical_attack * self.level

    @property
    def magical_attack(self):
        """Calculate magical attack based on level."""
        return self.__magical_attack * self.level

    @property
    def drop_experience(self):
        """Calculate drop experience based on level."""
        return self.__drop_experience * self.level


@dataclass
class RoundConfig:
    """Configuration for a fight round."""

    fighter: Fighter
    round_number: int
    wait_after_finish: int  # seconds


@dataclass
class FightEvent:
    """An event that occurs during a fight."""

    timestamp: datetime
    action: str
    round: int
    fighter: Fighter
    total_physical_damage: float
    total_magical_damage: float
