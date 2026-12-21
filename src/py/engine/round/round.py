#############################################################################
# Round
#############################################################################
from abc import ABC
from enum import Enum
from .roundcell import RoundCell
from .roundleek import RoundLeek, RoundAllie, RoundEnemy, RoundMe
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..board import _Board

class Round(ABC):
    
    class Who(Enum):
        ME = "ME"
        BOTH = "BOTH"
        HIM = "HIM"
    
    roundMe:RoundMe
    id:int
    roundCells:list[RoundCell]
    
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
        self.roundCells = [RoundCell(self, cell) for cell in board.cells]

#############################################################################
# SimulatedRound
#############################################################################
class SimulatedRound(Round):

    ##
    # __init__
    ##
    def __init__(self, board:"_Board", clone:Round):
        pass
