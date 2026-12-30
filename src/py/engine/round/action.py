# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Représente les actions simulé que va faire un leek."""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .roundleek import RoundLeek
    from .round import Round


########################################################################################
# Action
########################################################################################
class Action(ABC):
    """Action que doit realiser un leek en simulation en ou vrai."""
    _entity:Entity

    ##
    # execute
    # on ne fait un update du round qu apres avoir executer toutes les actions pour
    # economiser des operations
    ##
    @abstractmethod
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        

    ##
    # simulate
    ##
    @abstractmethod
    def simulate(self, roundObj:Round) -> None:
        """Simule une action dans le round."""


########################################################################################
# SetWeaponAction
########################################################################################
class SetWeaponAction(Action):
    """Simulation d'un Fight.me.setWeapon."""

    __weapon:Weapon

    ##
    # __init__
    ##
    def __init__(self, entity:Entity, weapon:Weapon) -> None:
        """Constructeur."""
        self.__weapon = weapon
        self._entity = entity

    ##
    # execute
    # on ne fait un update du round qu apres avoir executer toutes les actions pour
    # economiser des operations
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        Fight.me.setWeapon(self.__weapon)

    ##
    # simulate
    ##
    def simulate(self, roundObj:Round) -> None:
        """Simule une action dans le round."""
        roundObj.simulateSetWeapon(self._entity, self.__weapon)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: {self.__weapon.name}"


########################################################################################
# MoveAction
########################################################################################
class MoveAction(Action):
    """Simulation d'un déplacement vers une cellule."""

    __cell:Cell
    __usedMP:int

    ##
    # __init__
    ##
    def __init__(self, entity:Entity, cell:Cell, usedMP:int) -> None:
        """Constructeur."""
        self.__cell = cell
        self.__usedMP = usedMP
        self._entity = entity

    ##
    # execute
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        Fight.me.moveToward(self.__cell)

    ##
    # simulate
    ##
    def simulate(self, roundObj:Round) -> None:
        """Simule une action dans le round."""
        roundObj.simulateMoveToward(self._entity, self.__cell, self.__usedMP)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: {self.__cell.id}"


########################################################################################
# ChipAction
########################################################################################
class ChipAction(Action):
    """Simulation d'utilisation d'une chip."""

    __chip:Chip
    __targetCell:Cell

    ##
    # __init__
    ##
    def __init__(self, entity:Entity, chip:Chip, targetCell:Cell) -> None:
        """Constructeur."""
        self.__targetCell = targetCell
        self.__chip = chip
        self._entity = entity

    ##
    # execute
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        Fight.me.useChipOnCell(self.__chip, self.__targetCell)

    ##
    # simulate
    ##
    def simulate(self, roundObj:Round) -> None:
        """Simule une action dans le round."""
        roundObj.simulateUseChipOnCell(self._entity, self.__chip, self.__targetCell)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: use {self._entity.name} on {self.__targetCell.id}"  # ruff: ignore[line-too-long]


########################################################################################
# WeaponAction
########################################################################################
class WeaponAction(Action):
    """Simulation d'utilisation d'une arme. On ne verifie pas que l'arme est degaine."""

    __targetCell:Cell

    ##
    # __init__
    ##
    def __init__(self, entity:Entity, targetCell:Cell) -> None:
        """Constructeur."""
        self.__targetCell = targetCell
        self._entity = entity

    ##
    # execute
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        Fight.me.useWeaponOnCell(self.__targetCell)

    ##
    # simulate
    ##
    def simulate(self, roundObj:Round) -> None:
        """Simule une action dans le round."""
        roundObj.simulateUseWeaponOnCell(self._entity, self.__targetCell)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: use on {self.__targetCell.id}"  # ruff: ignore[line-too-long]
