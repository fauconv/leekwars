# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Caracteristiques changeante des outils."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from .action import UseChipAction, SetWeaponAction
from .constants import AOE_DEC_LINE_FACTOR, SET_WEAPON_COST
from .tool import ChipTool, Tool, WeaponTool

if TYPE_CHECKING:
    from .boardcell import InterCellInfo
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
    # isUsable()
    ##
    def isUsable(self) -> bool:
        """Le tool est il utilisable maintenant.

        Returns:
            true si le tool est utilisable.
        """
        return self.cooldown == 0 and self.usable != 0

    ##
    # simulateUseOnCell
    ##
    @abstractmethod
    def simulateUseOnCell(self, targetCell:Cell) -> None:
        """Simule l utilisation du tool sans faire d'update."""
        raise NotImplementedError

    ##
    # _simulateUseOnCell
    ##
    def _simulateUseOnCell(self, targets:list[Entity], cell:Cell) -> None:
        """Macro pour les simuateUseOnCell."""
        t = self.tool
        cost = t.cost
        owner = self.owner
        owner.minTP -= cost
        owner.maxTP -= cost
        owner.midTP -= cost
        self.cooldown = t.cooldown
        if self.usable > 0:
            self.usable -= 1
        midCriticalLuck:float = owner.midAgility / 1000.0
        if owner.maxAgility <= 0:
            midCriticalLuck = 0.0
        elif midCriticalLuck > 1.0:
            midCriticalLuck = 1.0
        nbTargets:int = len(targets)
        from .board import Board  # ruff: ignore[import-outside-top-level]
        inters:list[InterCellInfo] = Board.boardCells[cell.id].interCellInfo
        AoEs:list[float] = [max(0.0,
                1.0 - inters[self.roundObj.roundLeeks[entity].currentCell.id].distance *
                AOE_DEC_LINE_FACTOR) for entity in targets]

        for effect in t.boardEffects:
            if effect.modOnCast:
                effect.simulateUse(owner, owner, 1.0, 1, midCriticalLuck)
            else:
                for i, entity in enumerate(targets):
                    target:RoundLeek = self.roundObj.roundLeeks[entity]
                    effect.simulateUse(owner, target, AoEs[i],
                                       nbTargets, midCriticalLuck)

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

    ##
    # simulateSetWeapon
    ##
    def simulateSetWeapon(self) -> None:
        """Simule un setWeapon sans faire d'update."""
        owner:RoundLeek = self.owner
        owner.minTP -= SET_WEAPON_COST
        owner.maxTP -= SET_WEAPON_COST
        owner.midTP -= SET_WEAPON_COST
        owner.roundWeapon = self

    ##
    # setWeaponUpdate
    ##
    def setWeaponUpdate(self) -> None:
        """Racourcis pour setWeapon + update du round.

        Attention on ne verifie pas qu'on a assez de PT pour le faire.
        """
        owner:RoundLeek = self.owner
        Fight.me.setWeapon(self.item)
        owner.minTP -= SET_WEAPON_COST
        owner.maxTP -= SET_WEAPON_COST
        owner.midTP -= SET_WEAPON_COST
        owner.roundWeapon = self

    ##
    # simulateUseOnCell
    ##
    def simulateUseOnCell(self, targetCell:Cell) -> None:
        """Simule l utilisation de l arme sans faire d'update.

        Ne verifie pas qu'on a bien l'arme dans la main.
        """
        self._simulateUseOnCell(Fight.me.weaponTargets(targetCell, self.item),
                                targetCell)  # TODO: Refaire la fonction manuelle
    
    ##
    # addUseAction
    ##
    def addSetWeaponAction(self) -> None:
        """Ajoute une action setWeapon."""
        self.owner.actionsStack.append(SetWeaponAction(self))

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

    ##
    # simulateUseOnCell
    ##
    def simulateUseOnCell(self, targetCell:Cell) -> None:
        """Simule l utilisation d une chip sans faire d'update."""
        self._simulateUseOnCell(Fight.me.chipTargets(self.item, targetCell),
                                targetCell)  # TODO: Refaire la fonction manuellement

    ##
    # addUseAction
    ##
    def addUseChipAction(self, targetCell:Cell) -> None:
        """Ajoute une action d'utilisation de la chip au owner."""
        self.owner.actionsStack.append(UseChipAction(self, targetCell))
