#############################################################################
# BoardLeek
#############################################################################
from abc import ABC, abstractmethod
from .tool import WeaponTool, ChipTool, Tool
from .boardeffect import BoardEffect
from typing import TYPE_CHECKING, Any
if TYPE_CHECKING:
    System: Any
    Fight: Any
    Debug: Any
    Cell: Any
    Field: Any
    Feature: Any
    Effect: Any
    Color: Any
    Registers: Any
    Item: Any
    Weapon: Any
    Chip: Any
    Entity: Any

class BoardLeek(ABC):
    """Encapsule un leek"""

    name:str
    turnOrder:int
    maxAOERange:int
    maxWeaponRange:int
    isMe:bool
    isAllie:bool
    isEnemy:bool
    isSummon:bool
    playBeforeMe:bool
    needsLos:bool
    leek:Entity

    weapons:dict[int,WeaponTool]
    chips:dict[int,ChipTool]

    # ici il y a toutes les categories dynamiquement

    ##
    # __init__
    ##
    def __init__(self, leek:Entity, id:int):
        self.turnOrder = leek.turnOrder
        self.name = leek.name
        self.id   = id # attention Entity.id != self.id
        self.entity = leek
        self.maxAOERange = 0
        self.weapons = {}
        self.chips = {}
        self.needsLos = True
        for category in BoardEffect.Category:
            setattr(self, category, [])
    
        weapons:list[Weapon] = leek.weapons
        for weapon in weapons:
            weaponTool:WeaponTool = WeaponTool(weapon, self)
            self.weapons[weaponTool.id] = weaponTool
            for category in weaponTool.categories:
                getattr(self,category).append(weaponTool)
            if BoardEffect.Category.DAMAGE in weaponTool.categories and weaponTool.maxAOERange > self.maxAOERange:
                self.maxWeaponRange = self.maxAOERange = weaponTool.maxAOERange
            self.needsLos = weaponTool.needsLos and self.needsLos
        chips:list[Chip] = leek.chips
        for chip in chips:
            chipTool:ChipTool = ChipTool(chip, self)
            self.chips[chipTool.id] = chipTool
            for category in chipTool.categories:
                getattr(self,category).append(chipTool)
            if BoardEffect.Category.DAMAGE in chipTool.categories and chipTool.maxAOERange > self.maxAOERange:
                self.maxAOERange = chipTool.maxAOERange
            self.needsLos = chipTool.needsLos and self.needsLos

    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__} : ({self.name}) maxAOE: {self.maxAOERange}"

#############################################################################
# BoardMe
#############################################################################
class BoardMe(BoardLeek):
    """Encapsule un Me"""
    
    ##
    # __init__
    ##
    def __init__(self) -> None:
        self.isMe     = True
        self.isAllie  = True
        self.isEnemy  = False
        self.isSummon = False
        super().__init__(Fight.me, 0)
        self.playBeforeMe = False

#############################################################################
# BoardEnemy
#############################################################################
class BoardEnemy(BoardLeek):
    """Encapsule un Leek ennemi"""
    
    ##
    # __init__
    ##
    def __init__(self, leek:Entity, id:int, myTurnOrder:int) -> None:
        self.isMe     = False
        self.isAllie  = False
        self.isEnemy  = True
        self.isSummon = False
        super().__init__(leek, id)
        self.playBeforeMe = self.turnOrder < myTurnOrder

#############################################################################
# BoardAllie
#############################################################################
class BoardAllie(BoardLeek):
    """Encapsule un Leek allie"""
    
    ##
    # __init__
    ##
    def __init__(self, leek:Entity, id:int, myTurnOrder:int) -> None:
        self.isMe     = False
        self.isAllie  = True
        self.isEnemy  = False
        self.isSummon = False
        super().__init__(leek, id)
        self.playBeforeMe = self.turnOrder < myTurnOrder