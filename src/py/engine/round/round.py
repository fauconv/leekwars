#############################################################################
# Round
#############################################################################
from abc import ABC
from enum import Enum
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
        self.leeksOnCells = [None] * 613

#############################################################################
# SimulatedRound
#############################################################################
class SimulatedRound(Round):

    ##
    # __init__
    ##
    def __init__(self, board:"_Board", clone:Round):
        pass
