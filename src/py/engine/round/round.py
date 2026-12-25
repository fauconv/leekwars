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


############################################################################
# Round
############################################################################
class Round(ABC):
    """Représente un tour de jeu réel ou simulé."""
    class Who(IntEnum):
        """Enum for whoHasMaxAOERange.

        ME = -1
        BOTH = 0
        HIM = 1
        """
        ME = -1
        BOTH = 0
        HIM = 1

    roundMe:RoundMe
    id:int
    roundLeeksOnCell: list[RoundLeek | None]

    roundEnemies:dict[int,RoundEnemy]
    roundAllies:dict[int,RoundAllie]

    maxAOERange:int
    whoHasMaxAOERange:Who


#############################################################################
# RealRound
#############################################################################
class RealRound(Round):
    """Un tour de jeu réel."""

    ##
    # __init__
    ##
    def __init__(self, board:"_Board", previousRound:Round | None = None,
                 prevPreviousRound:Round | None = None) -> None:
        """Initialise un tour de jeu ou le clone

        Args:
            board (_Board): _description_
            previousRound (Round | None, optional): _description_. Defaults to None.
            prevPreviousRound (Round | None, optional): _description_. Defaults to None.
        """
        # cells creation
        self.roundLeeksOnCell = [None] * board.NB_CELLS
        self.id = Fight.turn
        self.whoHasMaxAOERange = Round.Who.ME
        self.roundEnemies = {}
        self.roundAllies = {}

        # add me et enemies
        if previousRound is not None and prevPreviousRound is not None:
            centerInter:list[InterCellInfo] = board.centerBoardCell.interCellInfo
            self.roundMe = RoundMe(self, board.me, centerInter, previousRound.roundMe, prevPreviousRound.roundMe)
            self.roundLeeksOnCell[self.roundMe.currentCellId] = self.roundMe
            self.maxAOERange = self.roundMe.maxAOERange
            myInter:list[InterCellInfo] = board.boardCells[self.roundMe.currentCellId].interCellInfo
            for enemy in board.boardEnemies.values():
                if not enemy.entity.alive: continue
                self.appendEnemy(RoundEnemy(self, enemy, myInter, centerInter, previousRound.roundEnemies[enemy.id]))
        else:
            self.roundMe = RoundMe(self, board.me)
            self.roundLeeksOnCell[self.roundMe.currentCellId] = self.roundMe
            self.maxAOERange = self.roundMe.maxAOERange
            for enemy in board.boardEnemies.values():
                if not enemy.entity.alive: continue
                self.appendEnemy(RoundEnemy(self,enemy))
        
        # add allies
        for allie in board.boardAllies.values():
            if not allie.entity.alive: continue
            en:RoundAllie = RoundAllie(self,allie)
            self.roundAllies[en.id] = en
            self.roundLeeksOnCell[en.currentCellId] = en

    ##
    # appendEnemy
    ##
    def appendEnemy(self, en:RoundEnemy) -> None:
        self.roundEnemies[en.id] = en
        self.roundLeeksOnCell[en.currentCellId] = en
        if en.maxAOERange == self.maxAOERange:
            if self.whoHasMaxAOERange == Round.Who.ME:
                self.whoHasMaxAOERange = Round.Who.BOTH
        elif en.maxAOERange > self.maxAOERange:
            self.maxAOERange = en.maxAOERange
            self.whoHasMaxAOERange = Round.Who.HIM 
    
    ##
    # update
    ##
    def update(self):
        """
        mets a jour le round par rapport aux actions qui viennent d etre executer :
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
        toDelete:list[tuple[int,RoundEnemy]] = [(key, leek) for key, leek in self.roundEnemies.items() if not leek.leek.entity.alive]
        for id, leek in toDelete:
            self.roundLeeksOnCell[leek.currentCellId] = None
            del self.roundEnemies[id]
        toDelete2:list[tuple[int,RoundAllie]] = [(key, leek) for key, leek in self.roundAllies.items() if not leek.leek.entity.alive]
        for id, leek in toDelete2:
            self.roundLeeksOnCell[leek.currentCellId] = None
            del self.roundAllies[id]

        self.roundLeeksOnCell[self.roundMe.currentCellId] = None
        self.roundMe.update()
        self.roundLeeksOnCell[self.roundMe.currentCellId] = self.roundMe
        for leek in self.roundEnemies.values():
            self.roundLeeksOnCell[leek.currentCellId] = None
            leek.update()
            self.roundLeeksOnCell[leek.currentCellId] = leek
        for leek in self.roundAllies.values():
            self.roundLeeksOnCell[leek.currentCellId] = None
            leek.update()
            self.roundLeeksOnCell[leek.currentCellId] = leek
    
    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: {self.id}"


#############################################################################
# SimulatedRound
#############################################################################
class SimulatedRound(Round):

    ##
    # __init__
    ##
    def __init__(self, board:"_Board", clone:Round):

        # cells creation
        self.roundLeeksOnCell = [None] * board.NB_CELLS
        self.roundEnemies = {}
        self.roundAllies = {}

        self.id = clone.id
        self.maxAOERange = clone.maxAOERange
        self.whoHasMaxAOERange = clone.whoHasMaxAOERange

        # add me
        self.roundMe = RoundMe(self, clone.roundMe)
        self.roundLeeksOnCell[self.roundMe.currentCellId] = self.roundMe

        # add enemies
        for enemy in clone.roundEnemies.values():
            en = RoundEnemy(self, enemy)
            self.roundLeeksOnCell[en.currentCellId] = en
            self.roundEnemies[en.id] = en
        
        # add allies
        for enemy in clone.roundAllies.values():
            en = RoundAllie(self, enemy)
            self.roundLeeksOnCell[en.currentCellId] = en
            self.roundAllies[en.id] = en
