# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Gèrer les tours de jeu."""

from abc import ABC
from enum import IntEnum
from typing import TYPE_CHECKING

from .roundleek import RoundAllie, RoundEnemy, RoundLeek, RoundMe

if TYPE_CHECKING:
    from ..board import _Board
    from ..boardcell import InterCellInfo


########################################################################################
# Round
########################################################################################
class Round(ABC):
    """Représente un tour de jeu réel ou simulé."""

    class Who(IntEnum):
        """Enum for whoHasMaxAOERange.

        ME   = -1
        BOTH = 0
        HIM  = 1
        """
        ME   = -1
        BOTH = 0
        HIM  = 1

    roundMe:RoundMe
    id:int
    roundLeeksOnCell: list[RoundLeek | None]

    roundEnemies:dict[Entity,RoundEnemy]
    roundAllies:dict[Entity,RoundAllie]

    maxAOERange:int
    whoHasMaxAOERange:Who


########################################################################################
# RealRound
########################################################################################
class RealRound(Round):
    """Un tour de jeu réel."""

    ##
    # __init__
    ##
    def __init__(self, board:"_Board", previousRound:Round | None = None,
                 prevPreviousRound:Round | None = None) -> None:
        """Initialise un tour de jeu ou le clone.

        Args:
            board (_Board): le plateau du jeu.
            previousRound (Round | None, optional): le round precedent.
            prevPreviousRound (Round | None, optional): le round encore avant.
        """
        # cells creation
        self.roundLeeksOnCell = [None] * board.NB_CELLS  # pyright: ignore[reportOperatorIssue]
        self.id = Fight.turn
        self.whoHasMaxAOERange = Round.Who.ME
        self.roundEnemies = {}
        self.roundAllies = {}

        # add me et enemies
        if previousRound is not None and prevPreviousRound is not None:
            centerInter:list[InterCellInfo] = board.centerBoardCell.interCellInfo
            self.roundMe = RoundMe(self, board.boardMe, centerInter,
                                   previousRound.roundMe, prevPreviousRound.roundMe)
            self.roundLeeksOnCell[self.roundMe.currentCell.id] = self.roundMe
            self.maxAOERange = self.roundMe.maxAOERange
            myInter:list[InterCellInfo] = board.boardCells[
                self.roundMe.currentCell.id
            ].interCellInfo
            for enemy in board.boardEnemies.values():
                if not enemy.entity.alive:
                    continue
                self.appendEnemy(RoundEnemy(self, enemy, myInter, centerInter,
                                            previousRound.roundEnemies[enemy.entity]))
        else:
            self.roundMe = RoundMe(self, board.boardMe)
            self.roundLeeksOnCell[self.roundMe.currentCell.id] = self.roundMe
            self.maxAOERange = self.roundMe.maxAOERange
            for enemy in board.boardEnemies.values():
                if not enemy.entity.alive:
                    continue
                self.appendEnemy(RoundEnemy(self,enemy))

        # add allies
        for allie in board.boardAllies.values():
            if not allie.entity.alive:
                continue
            en:RoundAllie = RoundAllie(self,allie)
            self.roundAllies[en.entity] = en
            self.roundLeeksOnCell[en.currentCell.id] = en

    ##
    # appendEnemy
    ##
    def appendEnemy(self, en:RoundEnemy) -> None:
        """Juste pour factoriser le code de l init."""
        self.roundEnemies[en.entity] = en
        self.roundLeeksOnCell[en.currentCell.id] = en
        if en.maxAOERange == self.maxAOERange:
            if self.whoHasMaxAOERange == Round.Who.ME:
                self.whoHasMaxAOERange = Round.Who.BOTH
        elif en.maxAOERange > self.maxAOERange:
            self.maxAOERange = en.maxAOERange
            self.whoHasMaxAOERange = Round.Who.HIM

    ##
    # update
    ##
    def update(self) -> None:
        """Mets a jour le round par rapport aux actions qui viennent d etre executer.

            - met a jour la liste des leek vivant
            - met a jour la liste des chip dispo de chaque leek
            - met a jour les valeurs caracteristique des leek
            - met a jour les leekOnCell
            - met a jour le setWeapon
            - clear les actions

        Ne mets PAS a jour :
            - whoHasMaxAOERange
            - maxAOERange
        """
        toDelete:list[tuple[Entity,RoundEnemy]] = [
            (key, leek)
            for key, leek in self.roundEnemies.items()
            if not leek.entity.alive
        ]
        for leekId, leek in toDelete:
            self.roundLeeksOnCell[leek.currentCell.id] = None
            del self.roundEnemies[leekId]
        toDelete2:list[tuple[Entity,RoundAllie]] = [
            (key, leek)
            for key, leek in self.roundAllies.items()
            if not leek.entity.alive
        ]
        for leekId, leek in toDelete2:
            self.roundLeeksOnCell[leek.currentCell.id] = None
            del self.roundAllies[leekId]

        self.roundLeeksOnCell[self.roundMe.currentCell.id] = None
        self.roundMe.update()
        self.roundLeeksOnCell[self.roundMe.currentCell.id] = self.roundMe
        for leek in self.roundEnemies.values():
            self.roundLeeksOnCell[leek.currentCell.id] = None
            leek.update()
            self.roundLeeksOnCell[leek.currentCell.id] = leek
        for leek in self.roundAllies.values():
            self.roundLeeksOnCell[leek.currentCell.id] = None
            leek.update()
            self.roundLeeksOnCell[leek.currentCell.id] = leek

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: {self.id}"


########################################################################################
# SimulatedRound
########################################################################################
class SimulatedRound(Round):
    """Simulation d'un tour de jeu."""

    ##
    # __init__
    ##
    def __init__(self, board:"_Board", clone:Round) -> None:
        """Cree une simulation ou clone un round existant."""
        # cells creation
        self.roundLeeksOnCell = [None] * board.NB_CELLS
        self.roundEnemies = {}
        self.roundAllies = {}

        self.id = clone.id
        self.maxAOERange = clone.maxAOERange
        self.whoHasMaxAOERange = clone.whoHasMaxAOERange

        # add me
        self.roundMe = RoundMe(self, clone.roundMe)
        self.roundLeeksOnCell[self.roundMe.currentCell.id] = self.roundMe

        # add enemies
        for enemy in clone.roundEnemies.values():
            en = RoundEnemy(self, enemy)
            self.roundLeeksOnCell[en.currentCell.id] = en
            self.roundEnemies[en.entity] = en

        # add allies
        for ally in clone.roundAllies.values():
            en = RoundAllie(self, ally)
            self.roundLeeksOnCell[en.currentCell.id] = en
            self.roundAllies[en.entity] = en
