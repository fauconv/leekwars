#############################################################################
# Action
#############################################################################
from abc import ABC, abstractmethod
from enum import Enum
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .roundleek import RoundLeek

class Action(ABC):
    """Action que doit realiser un leek en simulation en ou vrai """
    __shooterLeek:"RoundLeek"

    ##
    # execute
    ##
    @abstractmethod
    def execute(self) -> None:
        """on ne fait un update du round qu apres avoir executer toutes les actions pour economiser des operations"""

    ##
    # simulate
    ##
    @abstractmethod
    def simulate(self) -> None:
        """Abstract"""

#############################################################################
# SetWeaponAction
#############################################################################
class SetWeaponAction(Action):

    __weapon:Weapon

    ##
    # __init__
    ##
    def __init__(self, shooterLeek:RoundLeek, weapon:Weapon) -> None:
        self.__weapon = weapon
        self.__shooterLeek = shooterLeek

    ##
    # execute
    ##
    def execute(self) -> None:
        Fight.me.setWeapon(self.__weapon) # on ne peut pas faire self.__shooterLeek.leek.entity.setWeapon mais on peut faire self.__shooterLeek.setWeapon

    ##
    # simulate
    ##
    def simulate(self) -> None:
        pass
        # self.__shooterLeek.simulateSetWeapon(self.__weapon)
    
    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: {self.__weapon.name}"

#############################################################################
# MoveAction
#############################################################################
class MoveAction(Action):

    __cell:Cell
    __usedMP:int

    ##
    # __init__
    ##
    def __init__(self, shooterLeek:RoundLeek, cell:Cell, usedMP:int) -> None:
        self.__cell = cell
        self.__usedMP = usedMP
        self.__shooterLeek = shooterLeek

    ##
    # execute
    ##
    def execute(self) -> None:
        Fight.me.moveToward(self.__cell) # on ne peut pas faire self.__shooterLeek.leek.entity.moveToward mais on peut faire self.__shooterLeek.moveToward

    ##
    # simulate
    ##
    def simulate(self) -> None:
        pass
        # self.__shooterLeek.simulateMoveToward(self.__cell)
    
    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: {self.__cell.id}"

#############################################################################
# ToolAction
#############################################################################
class ToolAction(Action):

    __toolId:int
    __targetCell:Cell

    ##
    # __init__
    ##
    def __init__(self, shooterLeek:RoundLeek, toolId:int, targetCell:Cell, usedMP:int) -> None:
        self.__targetCell = targetCell
        self.__toolId = toolId
        self.__shooterLeek = shooterLeek

    ##
    # execute
    ##
    def execute(self) -> None:
        pass
        # self.__shooterLeek.roundTools[self.__toolId].useOnCell(self.__targetCell)

    ##
    # simulate
    ##
    def simulate(self) -> None:
        pass
        # self.__shooterLeek.roundTools[self.__toolId].simulateUseOnCell(self.__targetCell)
    
    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: use {self.__shooterLeek.roundTools[self.__toolId].tool.item.name} on {self.__targetCell.id}"







