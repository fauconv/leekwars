#############################################################################
# Round
#############################################################################
from abc import ABC
from enum import Enum
from .roundleek import RoundLeek, RoundAllie, RoundEnemy, RoundMe
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..board import _Board
    from ..boardcell import InterCellInfo

class Round(ABC):
    
    class Who(Enum):
        ME = "ME"
        BOTH = "BOTH"
        HIM = "HIM"
    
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
    def __init__(self, board:"_Board", previousRound:Round|None = None):
        
        # cells creation
        self.leeksOnCells = [None] * board.NB_CELLS
        self.id = Fight.turn

        if previousRound is not None:
            # add me et enemies
            self.roundMe = RoundMe(self, board.me, previousRound.roundMe)
            self.roundLeeks[self.roundMe.id] = self.roundMe
            self.maxAOERange = self.roundMe.maxAOERange
            myInter:list[InterCellInfo|None] = board.cells[self.roundMe.currentCellId].interCellInfo
            pass
        else:
            pass


#############################################################################
# SimulatedRound
#############################################################################
class SimulatedRound(Round):

    ##
    # __init__
    ##
    def __init__(self, board:"_Board", clone:Round):
        pass
