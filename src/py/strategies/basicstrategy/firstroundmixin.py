# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Mixin de basics strategy, gérant le premier tour."""

from leekwars.src.py.engine import (
    Board,
    BoardEnemy,
    BoardMe,
    RoundEnemy,
    RoundMe,
    RoundWeapon,
)
from leekwars.src.py.utils import dictfirst


#############################################################################            
# FirstRoundMixin
#############################################################################
class FirstRoundMixin:
    """Mixin de basics strategy, gérant le premier tour."""

    boardEnemy:BoardEnemy

    ##
    # firstTurn
    ##
    def firstTurn(self) -> None:
        """Premier tour."""
        roundMe:RoundMe = Board.currentRound.roundMe
        roundEnemy:RoundEnemy = Board.currentRound.roundEnemies[self.boardEnemy.id]
        myCurrentCellId:int = roundMe.currentCellId
        enemyCurrentCellId:int = roundEnemy.currentCellId
        myEntity:Me = Board.boardMe.entity
        boardMe:BoardMe = Board.boardMe

        # choix de l arme
        weaponId:int = 0
        if self.boardEnemy.maxWeaponRange <= 5 and Weapon.shotgun.id in boardMe.weaponTools:
            weaponId = Weapon.shotgun.id
        elif Weapon.magnum.id in boardMe.weaponTools:
            weaponId = Weapon.magnum.id

        if weaponId != 0:
            roundMe.setWeaponUpdate(weaponId)
        else:
            roundWeapon:RoundWeapon|None = dictfirst(roundMe.roundWeapons)
            if roundWeapon is not None:
                roundMe.setWeaponUpdate(roundWeapon.id)
                Debug.log(f"FirstRoundMixin.firstTurn: Weapon({roundWeapon.tool.item.name}) nom prévu par la stratégie.")
                Registers.set(f"({roundWeapon.tool.item.name}) FirstRoundMixin.firstTurn",f"Weapon({roundWeapon.tool.item.name}) nom prévu par la stratégie.")
            else:
                Debug.log(f"FirstRoundMixin.firstTurn: Pas d'arme.")
                Registers.set("FirstRoundMixin.firstTurn", "Pas d'arme.")

        
        
