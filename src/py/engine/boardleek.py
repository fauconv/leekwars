#############################################################################
# BoardLeek
#############################################################################
from abc import ABC, abstractmethod
from .tool import WeaponTool, ChipTool, Tool

class BoardLeek(ABC):
    """Encapsule un leek"""

    turnOrder:int
    maxAOERange:int
    maxWeaponRange:int
    isMe:bool
    isAllie:bool
    isEnemy:bool
    isSummon:bool
    playBeforeMe:bool
    needLos:bool

    weapons:list[WeaponTool]
    chips:list[ChipTool]
    tools:dict[int,Tool]
    categories:dict[str,list[Tool]]

    ##
    # __init__
    ##
    def __init__(self, leek:Entity):
        self.turnOrder = leek.turnOrder
        self.maxAOERange = 10    # TODO: pour le test
        self.maxWeaponRange = 10 # TODO: pour le test

#############################################################################
# BoardLeek
#############################################################################
class BoardMe(BoardLeek):
    """Encapsule un Me"""
    
    ##
    # __init__
    ##
    def __init__(self):
        isMe     = True
        isAllie  = True
        isEnemy  = False
        isSummon = False
        super().__init__(Fight.me)
        playBeforeMe = False