# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Caracteristiques changeante des outils."""

from __future__ import annotations

from abc import ABC

from ..tool import ChipTool, Tool, WeaponTool


########################################################################################
# RoundTool
########################################################################################
class RoundTool(ABC):
    """Partie commune a Chip et Weapon (Item)."""

    tool:Tool
    item: Chip | Weapon
    usable:int  # si usable == -1 il n y a pas de limite d utilisation
    cooldown:int

    ##
    # __init__
    ##
    def __init__(self, tool:Tool | RoundTool) -> None:
        """Constructeur."""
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
    # isUsable()
    ##
    def isUsable(self) -> bool:
        """Le tool est il utilisable maintenant.

        Returns:
            true si le tool est utilisable.
        """
        return self.cooldown == 0 and self.usable != 0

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
    def __init__(self, tool:WeaponTool | RoundWeapon) -> None:
        """Constructeur."""
        self.cooldown = 0  # if tool.class.super.name == "Tool" inutile ici car la
        # valeur va etre ecrase dans super()
        super().__init__(tool)


########################################################################################
# RoundChip
########################################################################################
class RoundChip(RoundTool):
    """Chip."""

    item:Chip  # pyright: ignore[reportIncompatibleVariableOverride]

    ##
    # __init__
    ##
    def __init__(self, tool:ChipTool | RoundChip, *, isMe:bool) -> None:
        """Constructeur."""
        super().__init__(tool)
        if isinstance(tool, ChipTool):
            self.cooldown = tool.item.currentCooldown
            if not isMe and self.cooldown > 0:
                self.cooldown -= 1  # on veut le cooldown du PROCHAIN tour des autres
                # joueurs pas son cooldown courant
