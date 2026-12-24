#############################################################################
# RoundTool
#############################################################################
from __future__ import annotations
from abc import ABC
from typing import TYPE_CHECKING
from ..tool import Tool, ChipTool, WeaponTool
if TYPE_CHECKING:
    from .round import Round
    from .roundleek import RoundLeek

class RoundTool(ABC):
    
    id:int
    tool:Tool
    roundObj:"Round"
    owner:"RoundLeek"
    usable:int  # si usable == -1 il n y a pas de limite d utilisation
    cooldown:int

    ##
    # __init__
    ##
    def __init__(self, owner:"RoundLeek", tool:Tool|RoundTool):
        self.owner = owner
        self.roundObj = owner.roundObj
        self.id = tool.id
        if isinstance(tool, RoundTool):
            #clonage
            self.tool = tool.tool
            self.usable = tool.usable
            self.cooldown = tool.cooldown
        else:
            self.tool = tool
            self.usable = tool.maxUses
            # self.cooldown est initialise dans les classes enfants
    
    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: {self.tool.item.name}"

#############################################################################
# RoundWeapon
#############################################################################
class RoundWeapon(RoundTool):

    ##
    # __init__
    ##
    def __init__(self, owner:"RoundLeek", tool:WeaponTool|RoundTool):
        self.cooldown = 0 # if tool.class.super.name == "Tool" inutile ici car la valeur va etre ecrase dans super()
        super().__init__(owner, tool);

#############################################################################
# RoundChip
#############################################################################
class RoundChip(RoundTool):

    ##
    # __init__
    ##
    def __init__(self, owner:"RoundLeek", tool:ChipTool|RoundTool):
        super().__init__(owner, tool);
        if isinstance(tool, ChipTool):
            self.cooldown = tool.item.currentCooldown
            if not self.owner.leek.isMe and self.cooldown > 0:
                self.cooldown -= 1 # on veut le cooldown du PROCHAIN tour des autres joueurs pas son cooldown courant


