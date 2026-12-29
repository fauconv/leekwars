# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Caracteristiques changeante des outils."""

from __future__ import annotations

from abc import ABC
from typing import TYPE_CHECKING

from ..tool import ChipTool, Tool, WeaponTool

if TYPE_CHECKING:
    from .round import Round
    from .roundleek import RoundLeek


########################################################################################
# RoundTool
########################################################################################
class RoundTool(ABC):
    """Partie commune a Chip et Weapon (Item)."""

    tool:Tool
    item: Chip | Weapon
    roundObj:Round
    owner:RoundLeek
    usable:int  # si usable == -1 il n y a pas de limite d utilisation
    cooldown:int

    ##
    # __init__
    ##
    def __init__(self, owner:RoundLeek, tool:Tool | RoundTool) -> None:
        """Constructeur."""
        self.owner = owner
        self.roundObj = owner.roundObj
        self.item = tool.item
        if isinstance(tool, RoundTool):
            # clonage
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
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: {self.item.name}"


########################################################################################
# RoundWeapon
########################################################################################
class RoundWeapon(RoundTool):
    """Weapon."""

    item:Weapon  # pyright: ignore[reportIncompatibleVariableOverride]

    ##
    # __init__
    ##
    def __init__(self, owner:RoundLeek, tool:WeaponTool | RoundWeapon) -> None:
        """Constructeur."""
        self.cooldown = 0  # if tool.class.super.name == "Tool" inutile ici car la
        # valeur va etre ecrase dans super()
        super().__init__(owner, tool)


########################################################################################
# RoundChip
########################################################################################
class RoundChip(RoundTool):
    """Chip."""

    item:Chip  # pyright: ignore[reportIncompatibleVariableOverride]

    ##
    # __init__
    ##
    def __init__(self, owner:RoundLeek, tool:ChipTool | RoundChip) -> None:
        """Constructeur."""
        super().__init__(owner, tool)
        if isinstance(tool, ChipTool):
            self.cooldown = tool.item.currentCooldown
            if not self.owner.boardLeek.isMe and self.cooldown > 0:
                self.cooldown -= 1  # on veut le cooldown du PROCHAIN tour des autres
                # joueurs pas son cooldown courant
