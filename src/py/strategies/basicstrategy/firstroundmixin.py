# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Mixin de basics strategy, gérant le premier tour."""

from abc import ABC

from leekwars.src.py.engine import (
    Board,
    BoardEnemy,
    BoardMe,
    RoundMe,
    RoundWeapon,
)
from leekwars.src.py.utils import dictfirst


########################################################################################
# FirstRoundMixin
########################################################################################
class FirstRoundMixin(ABC):
    """Mixin de basics strategy, gérant le premier tour."""

    boardEnemy:BoardEnemy

    ##
    # firstTurn
    ##
    def firstTurn(self) -> None:
        """Premier tour."""
        roundMe:RoundMe = Board.currentRound.roundMe
        boardMe:BoardMe = Board.boardMe

        # choix de l arme
        weapon:Weapon | None = None
        if (self.boardEnemy.maxWeaponRange <= Weapon.shotgun.maxRange and
            Weapon.shotgun in boardMe.weaponTools):
            weapon = Weapon.shotgun
        elif Weapon.magnum in boardMe.weaponTools:
            weapon = Weapon.magnum

        if weapon is not None:
            roundMe.setWeaponUpdate(roundMe.roundWeapons[weapon])
        else:
            roundWeapon:RoundWeapon | None = dictfirst(roundMe.roundWeapons)
            if roundWeapon is not None:
                roundMe.setWeaponUpdate(roundWeapon)
                Debug.log(f"FirstRoundMixin.firstTurn: Weapon({roundWeapon.item.name}) nom prévu par la stratégie.")  # ruff: ignore[E501]
                Registers.set(f"({roundWeapon.item.name}) FirstRoundMixin.firstTurn",f"Weapon({roundWeapon.item.name}) nom prévu par la stratégie.")  # ruff: ignore[E501]
            else:
                Debug.log("FirstRoundMixin.firstTurn: Pas d'arme.")
                Registers.set("FirstRoundMixin.firstTurn", "Pas d'arme.")
        relativeCenter:Cell | None  = roundMe.getRelativeCenter()
        if relativeCenter is not None:
            roundMe.moveTowardUpdate(relativeCenter)
