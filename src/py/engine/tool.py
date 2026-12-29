# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Caracteristique d'un weapon ou d'un chip qui ne varient pas pendant le combat."""

from abc import ABC
from typing import TYPE_CHECKING

from .boardeffect import BoardEffect

if TYPE_CHECKING:
    from .boardleek import BoardLeek


########################################################################################
# Tool
########################################################################################
class Tool(ABC):
    """une weapon ou un chip."""
    LAUNCH_TYPE_SQUARE = -1  # va a la suite des Item.LaunchType

    cost:int
    maxUses:int  # si == -1 il n y a pas de limite d utilisation
    minRange:int
    maxRange:int
    minAOERange:int
    maxAOERange:int
    AOERange:int
    cooldown:int
    needsLos:bool
    isChip:bool
    isAOE:bool
    isLaser:bool
    targetAllie:bool
    targetSummon:bool
    targetNonSummon:bool
    targetEnemy:bool
    targetCaster:bool
    areaType:int       # Enumeration
    launchType:int     # Enumeration
    AOELaunchType:int  # Enumeration

    owner:"BoardLeek"
    item:Weapon | Chip

    boardEffects:list[BoardEffect]
    categories:dict[BoardEffect.Category,BoardEffect.Category]

    ##
    # __init__
    ##
    def __init__(self, item:Weapon | Chip) -> None:  # ruff: ignore[too-many-branches]
        """Constructeur de la classe Tool (Abstract Base Class)."""
        self.item     = item
        self.areaType = item.area
        self.needsLos = item.needsLos
        self.cost     = item.cost
        self.maxUses  = item.maxUses
        self.launchType = item.launchType
        self.minRange = item.minRange
        self.maxRange = item.maxRange
        self.targetAllie = False
        self.targetSummon = False
        self.targetNonSummon = False
        self.targetEnemy = False
        self.targetCaster = False
        self.categories = {}
        self.boardEffects = []

        effects:list[Feature] = item.features
        for effect in effects:
            boardEffect:BoardEffect = BoardEffect(effect, self)
            self.boardEffects.append(boardEffect)
            self.categories[boardEffect.category] = boardEffect.category
            self.targetAllie     = self.targetAllie     or boardEffect.targetAllie  # ruff: ignore[multiple-spaces-before-keyword]
            self.targetCaster    = self.targetCaster    or boardEffect.targetCaster  # ruff: ignore[multiple-spaces-before-keyword]
            self.targetEnemy     = self.targetEnemy     or boardEffect.targetEnemy  # ruff: ignore[multiple-spaces-before-keyword]
            self.targetSummon    = self.targetSummon    or boardEffect.targetSummon  # ruff: ignore[multiple-spaces-before-keyword]
            self.targetNonSummon = self.targetNonSummon or boardEffect.targetNonSummon

        self.isLaser = False
        match self.areaType:
            case (Item.Area.POINT |
                  Item.Area.ALLIES |
                  Item.Area.ENEMIES |
                  Item.Area.FIRST_INLINE):
                self.isAOE = False
                self.maxAOERange = self.maxRange
                self.minAOERange = self.minRange
                self.AOERange = 0
                self.AOELaunchType = Item.LaunchType.LINE  # juste pour qu'il soit def
            case Item.Area.LASER_LINE:
                self.isAOE = False
                self.maxAOERange = self.maxRange
                self.minAOERange = self.minRange
                self.AOERange = 0
                self.isLaser = True
                self.AOELaunchType = Item.LaunchType.LINE
            case Item.Area.X_3:
                self.isAOE = True
                self.AOERange = 6
                self.AOELaunchType = Item.LaunchType.DIAGONAL
            case Item.Area.X_2:
                self.isAOE = True
                self.AOERange = 2
                self.AOELaunchType = Item.LaunchType.DIAGONAL
            case Item.Area.SQUARE_2:
                self.isAOE = True
                self.AOERange = 2
                self.AOELaunchType = self.LAUNCH_TYPE_SQUARE
            case Item.Area.CIRCLE_3:
                self.isAOE = True
                self.AOERange = 3
                self.AOELaunchType = Item.LaunchType.CIRCLE
            case Item.Area.CIRCLE_2:
                self.isAOE = True
                self.AOERange = 2
                self.AOELaunchType = Item.LaunchType.CIRCLE
            case Item.Area.PLUS_2:
                self.isAOE = True
                self.AOERange = 2
                self.AOELaunchType = Item.LaunchType.LINE
            case Item.Area.X_1:
                self.isAOE = True
                self.AOERange = 1
                self.AOELaunchType = Item.LaunchType.DIAGONAL
            case Item.Area.SQUARE_1:
                self.isAOE = True
                self.AOERange = 1
                self.AOELaunchType = self.LAUNCH_TYPE_SQUARE
            case Item.Area.PLUS_3:
                self.isAOE = True
                self.AOERange = 3
                self.AOELaunchType = Item.LaunchType.LINE
            case Item.Area.PERPENDICULAR_LINE:
                self.isAOE = True
                self.AOERange = 3
                self.AOELaunchType = Item.LaunchType.LINE
            case Item.Area.CIRCLE_1 | Item.Area.PLUS_1:
                self.isAOE = True
                self.AOERange = 1
                self.AOELaunchType = Item.LaunchType.LINE
            case _:
                self.isAOE = False
                self.maxAOERange = self.maxRange
                self.minAOERange = self.minRange
                self.AOERange = 0
                self.AOELaunchType = Item.LaunchType.LINE  # juste pour qu'il soit def
                Debug.log(f"Tool.__init__:AreaType ({self.areaType}) inconnu",Color.RED)
                Registers.set(f"({self.areaType}) Tool.__init__", f"AreaType ({self.areaType}) inconnu")  # ruff: ignore[line-too-long]

        self.maxAOERange = self.maxRange + self.AOERange
        self.minAOERange = max(self.minRange - self.AOERange,0)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: {self.item.name} ({self.maxAOERange})"


########################################################################################
# WeaponTool
########################################################################################
class WeaponTool(Tool):
    """Encapsulation d un weapon."""

    item:Weapon  # pyright: ignore[reportIncompatibleVariableOverride]

    def __init__(self, weapon:Weapon, owner:"BoardLeek") -> None:
        """Constructeur de la classe WeaponTool."""
        self.isChip = False
        self.cooldown = 0
        self.owner = owner
        super().__init__(weapon)


########################################################################################
# ChipTool
########################################################################################
class ChipTool(Tool):
    """Encapsulation d un chip."""

    item:Chip  # pyright: ignore[reportIncompatibleVariableOverride]

    def __init__(self, weapon:Chip, owner:"BoardLeek") -> None:
        """Constructeur de la classe ChipTool."""
        self.isChip = True
        self.cooldown = weapon.cooldown
        self.owner = owner
        super().__init__(weapon)
