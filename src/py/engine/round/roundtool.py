#############################################################################
# RoundTool
#############################################################################
from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, cast
from ..tool import Tool, ChipTool, WeaponTool
if TYPE_CHECKING:
    from .round import Round
    from .roundleek import RoundLeek

class RoundTool(ABC):
    
    tool:Tool
    roundObj:"Round"
    owner:"RoundLeek"
    usable:int  # si usable == -1 il n y a pas de limite d utilisation
    cooldown:int

    ##
    # __init__
    ##
    def __init__(self, owner:"RoundLeek", tool:Tool|RoundTool):
        pass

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
            self.cooldown = cast(Chip, tool.item).currentCooldown
            if self.owner.leek.isMe and self.cooldown > 0:
                self.cooldown -= 1 # on veut le cooldown du PROCHAIN tour des autres joueurs pas son cooldown courant


