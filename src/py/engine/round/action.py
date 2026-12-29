# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Représente les actions simulé que va faire un leek."""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .roundleek import RoundLeek


########################################################################################
# Action
########################################################################################
class Action(ABC):
    """Action que doit realiser un leek en simulation en ou vrai."""
    _shooterLeek:"RoundLeek"

    ##
    # execute
    ##
    @abstractmethod
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        # on ne fait un update du round qu apres avoir executer toutes les actions pour
        # economiser des operations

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

    __weapon:Weapon

    ##
    # __init__
    ##
    def __init__(self, shooterLeek:"RoundLeek", weapon:Weapon) -> None:
        """Constructeur."""
        self.__weapon = weapon
        self._shooterLeek = shooterLeek

    ##
    # execute
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        Fight.me.setWeapon(self.__weapon)
        # on ne peut pas faire self._shooterLeek.leek.entity.setWeapon
        # mais on peut faire self._shooterLeek.setWeapon

    ##
    # simulate
    ##
    def simulate(self) -> None:
        """Simule une action dans le round."""
        # self._shooterLeek.simulateSetWeapon(self.__weapon)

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
    def __init__(self, shooterLeek:"RoundLeek", cell:Cell, usedMP:int) -> None:
        """Constructeur."""
        self.__cell = cell
        self.__usedMP = usedMP
        self._shooterLeek = shooterLeek

    ##
    # execute
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        Fight.me.moveToward(self.__cell)
        # on ne peut pas faire self._shooterLeek.leek.entity.moveToward
        # mais on peut faire self._shooterLeek.moveToward

    ##
    # simulate
    ##
    def simulate(self) -> None:
        """Simule une action dans le round."""
        # self._shooterLeek.simulateMoveToward(self.__cell)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: {self.__cell.id}"


########################################################################################
# ToolAction
########################################################################################
class ToolAction(Action):
    """Simulation d'utilisation d'une arme ou d'une chip."""

    __item:Item
    __targetCell:Cell

    ##
    # __init__
    ##
    def __init__(self, shooterLeek:"RoundLeek", item:Item, targetCell:Cell) -> None:
        """Constructeur."""
        self.__targetCell = targetCell
        self.__item = item
        self._shooterLeek = shooterLeek

    ##
    # execute
    ##
    def execute(self) -> None:
        """Execute une action pour de vrai."""
        # self._shooterLeek.roundTools[self.__toolId].useOnCell(self.__targetCell)

    ##
    # simulate
    ##
    def simulate(self) -> None:
        """Simule une action dans le round."""
        # self._shooterLeek.roundTools[self.__toolId].simulateUseOnCell(
        # self.__targetCell)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: use {self.__item.name} on {self.__targetCell.id}"  # ruff: ignore[line-too-long]
