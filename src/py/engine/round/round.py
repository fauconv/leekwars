#############################################################################
# Round
#############################################################################
from abc import ABC
from enum import IntEnum
from .roundleek import RoundLeek, RoundAllie, RoundEnemy, RoundMe
from typing import TYPE_CHECKING, cast
if TYPE_CHECKING:
    from ..board import _Board
    from ..boardcell import InterCellInfo

class Round(ABC):
    
    class Who(IntEnum):
        ME = -1
        BOTH = 0
        HIM = 1
    
    roundMe:RoundMe
    id:int
    leeksOnCells: list[RoundLeek | None]
    
    roundEnemies:list[RoundEnemy]
    roundAllies:list[RoundAllie]
    roundLeeks:dict[int,RoundLeek]
  
    maxAOERange:int
    whoHasMaxAOERange:Who

#############################################################################
# RealRound
#############################################################################
class RealRound(Round):

    ##
    # __init__
    ##
    def __init__(self, board:"_Board", previousRound:Round|None = None, prevPreviousRound:Round|None = None) -> None:
        
        # cells creation
        self.leeksOnCells = [None] * board.NB_CELLS
        self.id = Fight.turn
        self.whoHasMaxAOERange = Round.Who.ME
        self.roundEnemies = []
        self.roundAllies = []
        self.roundLeeks = {}

        # add me et enemies
        if previousRound is not None and prevPreviousRound is not None:
            centerInter:list[InterCellInfo] = board.centerCell.interCellInfo
            self.roundMe = RoundMe(self, board.me, centerInter, previousRound.roundMe, prevPreviousRound.roundMe)
            self.leeksOnCells[self.roundMe.currentCellId] = self.roundMe
            self.roundLeeks[self.roundMe.id] = self.roundMe
            self.maxAOERange = self.roundMe.maxAOERange
            myInter:list[InterCellInfo] = board.cells[self.roundMe.currentCellId].interCellInfo
            for enemy in board.enemies:
                if not enemy.entity.alive: continue
                self.appendEnemy(RoundEnemy(self, enemy, myInter, centerInter, cast(RoundEnemy,previousRound.roundLeeks[enemy.id])))
        else:
            self.roundMe = RoundMe(self, board.me)
            self.roundLeeks[self.roundMe.id] = self.roundMe
            self.maxAOERange = self.roundMe.maxAOERange
            for enemy in board.enemies:
                if not enemy.entity.alive: continue
                self.appendEnemy(RoundEnemy(self,enemy))
        
        # add allies
        for allie in board.allies:
            if not allie.entity.alive: continue
            en:RoundAllie = RoundAllie(self,allie)
            self.roundAllies.append(en)
            self.roundLeeks[en.id] = en

    ##
    # appendEnemy
    ##
    def appendEnemy(self, en:RoundEnemy) -> None:
        self.roundEnemies.append(en)
        self.roundLeeks[en.id] = en
        self.leeksOnCells[en.currentCellId] = en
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
        """
        toDelete:list[int] = [key for key, leek in self.roundLeeks.items() if not leek.leek.entity.alive]
        for id in toDelete:
            del self.roundLeeks[id]
        for leek in self.roundLeeks.values():
            leek.update()
        pass # leekOnCell
    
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
        self.leeksOnCells = [None] * board.NB_CELLS
        self.roundEnemies = []
        self.roundAllies = []
        self.roundLeeks = {}

        self.id = clone.id
        self.maxAOERange = clone.maxAOERange
        self.whoHasMaxAOERange = clone.whoHasMaxAOERange

        # add me
        self.roundMe = RoundMe(self, clone.roundMe)
        self.leeksOnCells[self.roundMe.currentCellId] = self.roundMe
        self.roundLeeks[self.roundMe.id] = self.roundMe

        # add enemies
        for enemy in clone.roundEnemies:
            en = RoundEnemy(self, enemy)
            self.leeksOnCells[en.currentCellId] = en
            self.roundEnemies.append(en)
            self.roundLeeks[en.id] = en
        
        # add allies
        for enemy in clone.roundAllies:
            en = RoundAllie(self, enemy)
            self.leeksOnCells[en.currentCellId] = en
            self.roundAllies.append(en)
            self.roundLeeks[en.id] = en
