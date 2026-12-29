# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Encapsulation des caracteristiques d'un poireau sur le plateau de jeu."""

from abc import ABC

from .tool import BoardEffect, ChipTool, Tool, WeaponTool


########################################################################################
# BoardLeek
########################################################################################
class BoardLeek(ABC):
    """Caracteristiques fixes d'un poireau pendant un tour."""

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
    entity:Entity | Me

    weaponTools:dict[Weapon,WeaponTool]
    chipTools:dict[Chip,ChipTool]

    toolsByCategory:dict[BoardEffect.Category,list[Tool]]

    ##
    # __init__
    ##
    def __init__(self, leek:Entity | Me) -> None:
        """Constructeur de la classe BoardLeek."""
        self.turnOrder = leek.turnOrder
        self.name = leek.name
        self.entity = leek
        self.maxAOERange = 0
        self.maxWeaponRange = 0
        self.weaponTools = {}
        self.chipTools = {}
        self.needsLos = True
        self.toolsByCategory = {category: [] for category in BoardEffect.Category}

        weapons:list[Weapon] = leek.weapons
        for weapon in weapons:
            weaponTool:WeaponTool = WeaponTool(weapon, self)
            self.weaponTools[weaponTool.item] = weaponTool
            for category in weaponTool.categories:
                self.toolsByCategory[category].append(weaponTool)
            if (BoardEffect.Category.DAMAGE in weaponTool.categories and
                weaponTool.maxAOERange > self.maxAOERange):
                self.maxWeaponRange = self.maxAOERange = weaponTool.maxAOERange
            self.needsLos = weaponTool.needsLos and self.needsLos
        chips:list[Chip] = leek.chips
        for chip in chips:
            chipTool:ChipTool = ChipTool(chip, self)
            self.chipTools[chipTool.item] = chipTool
            for category in chipTool.categories:
                self.toolsByCategory[category].append(chipTool)
            if (BoardEffect.Category.DAMAGE in chipTool.categories and
                chipTool.maxAOERange > self.maxAOERange):
                self.maxAOERange = chipTool.maxAOERange
            self.needsLos = chipTool.needsLos and self.needsLos

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__} : ({self.name}) maxAOE: {self.maxAOERange}"


########################################################################################
# BoardMe
########################################################################################
class BoardMe(BoardLeek):
    """Encapsule un Me."""

    entity:Me  # pyright: ignore[reportIncompatibleVariableOverride]

    ##
    # __init__
    ##
    def __init__(self) -> None:
        """Constructeur de la classe BoardMe."""
        self.isMe     = True
        self.isAllie  = True
        self.isEnemy  = False
        self.isSummon = False
        super().__init__(Fight.me)
        self.playBeforeMe = False


########################################################################################
# BoardEnemy
########################################################################################
class BoardEnemy(BoardLeek):
    """Encapsule un Leek ennemi."""

    entity:Entity  # pyright: ignore[reportIncompatibleVariableOverride]

    ##
    # __init__
    ##
    def __init__(self, leek:Entity, myTurnOrder:int) -> None:
        """Constructeur de la classe BoardEnemy."""
        self.isMe     = False
        self.isAllie  = False
        self.isEnemy  = True
        self.isSummon = False
        super().__init__(leek)
        self.playBeforeMe = self.turnOrder < myTurnOrder


########################################################################################
# BoardAllie
########################################################################################
class BoardAllie(BoardLeek):
    """Encapsule un Leek allie."""

    entity:Entity  # pyright: ignore[reportIncompatibleVariableOverride]

    ##
    # __init__
    ##
    def __init__(self, leek:Entity, myTurnOrder:int) -> None:
        """Constructeur de la classe BoardAllie."""
        self.isMe     = False
        self.isAllie  = True
        self.isEnemy  = False
        self.isSummon = False
        super().__init__(leek)
        self.playBeforeMe = self.turnOrder < myTurnOrder
