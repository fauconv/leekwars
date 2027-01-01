# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Représente les actions simulé que va faire un leek."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .roundleek import RoundLeek
    from .roundtool import RoundChip, RoundWeapon


########################################################################################
# Action
########################################################################################
class Action(ABC):
    """Action que doit realiser un leek en simulation en ou vrai."""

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
    def simulate(self) -> None:
        """Simule une action dans le round."""


########################################################################################
# SetWeaponAction
########################################################################################
class SetWeaponAction(Action):
    """Simulation d'un Fight.me.setWeapon."""

    __roundWeapon:RoundWeapon

    ##
    # __init__
    ##
    def __init__(self, roundWeapon: RoundWeapon) -> None:
        """Constructeur."""
        self.__roundWeapon = roundWeapon

    ##
    # execute
    # on ne fait un update du round qu apres avoir executer toutes les actions pour
    # economiser des operations
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        Fight.me.setWeapon(self.__roundWeapon.item)

    ##
    # simulate
    ##
    def simulate(self) -> None:
        """Simule une action dans le round."""
        self.__roundWeapon.simulateSetWeapon()

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: {self.__roundWeapon.item.name}"


########################################################################################
# MoveAction
########################################################################################
class MoveAction(Action):
    """Simulation d'un déplacement vers une cellule."""

    __cell:Cell
    __usedMP:int
    __roundLeek: RoundLeek

    ##
    # __init__
    ##
    def __init__(self, roundLeek:RoundLeek, cell:Cell, usedMP:int) -> None:
        """Constructeur."""
        self.__cell = cell
        self.__usedMP = usedMP
        self.__roundLeek = roundLeek

    ##
    # execute
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        Fight.me.moveToward(self.__cell)

    ##
    # simulate
    ##
    def simulate(self) -> None:
        """Simule une action dans le round."""
        self.__roundLeek.simulateMoveToward(self.__cell, self.__usedMP)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: {self.__cell.id}"


########################################################################################
# UseChipAction
########################################################################################
class UseChipAction(Action):
    """Simulation d'utilisation d'une chip."""

    __roundChip:RoundChip
    __targetCell:Cell

    ##
    # __init__
    ##
    def __init__(self, roundChip:RoundChip, targetCell:Cell) -> None:
        """Constructeur."""
        self.__targetCell = targetCell
        self.__roundChip = roundChip

    ##
    # execute
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        Fight.me.useChipOnCell(self.__roundChip.item, self.__targetCell)

    ##
    # simulate
    ##
    def simulate(self) -> None:
        """Simule une action dans le round."""
        self.__roundChip.simulateUseOnCell(self.__targetCell)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: use {self.__roundChip.item.name} on {self.__targetCell.id}"  # ruff: ignore[line-too-long]


########################################################################################
# UseWeaponAction
########################################################################################
class UseWeaponAction(Action):
    """Simulation d'utilisation d'une arme. On ne verifie pas que l'arme est degaine."""

    __targetCell:Cell
    __roundLeek:RoundLeek

    ##
    # __init__
    ##
    def __init__(self, roundLeek:RoundLeek, targetCell:Cell) -> None:
        """Constructeur."""
        self.__targetCell = targetCell
        self.__roundLeek = roundLeek

    ##
    # execute
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        Fight.me.useWeaponOnCell(self.__targetCell)

    ##
    # simulate
    ##
    def simulate(self) -> None:
        """Simule une action dans le round."""
        if self.__roundLeek.roundWeapon is not None:
            self.__roundLeek.roundWeapon.simulateUseOnCell(self.__targetCell)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: use weapon on {self.__targetCell.id}"
