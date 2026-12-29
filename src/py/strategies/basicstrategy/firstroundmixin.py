# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Mixin de basics strategy, gérant le premier tour."""

from abc import ABC

from leekwars.src.py.engine import (
    Board,
    BoardEnemy,
    BoardMe,
    RoundEnemy,
    RoundMe,
    RoundWeapon,
)
from leekwars.src.py.utils import dictfirst

from .root import Root

########################################################################################
# FirstRoundMixin
########################################################################################
class FirstRoundMixin(Root, ABC):
    """Mixin de basics strategy, gérant le premier tour."""

    ##
    # firstTurn
    ##
    def firstTurn(self) -> None:
        """Premier tour."""
        self.roundMe = Board.currentRound.roundMe
        self.roundEnemy = Board.currentRound.roundEnemies[self.boardEnemy.entity]

        # choix de l arme
        weapon:Weapon | None = None
        if (self.boardEnemy.maxWeaponRange <= Weapon.shotgun.maxRange and
            Weapon.shotgun in Board.boardMe.weaponTools):
            weapon = Weapon.shotgun
        elif Weapon.magnum in Board.boardMe.weaponTools:
            weapon = Weapon.magnum

        if weapon is not None:
            self.roundMe.setWeaponUpdate(self.roundMe.roundWeapons[weapon])
        else:
            roundWeapon:RoundWeapon | None = dictfirst(self.roundMe.roundWeapons)
            if roundWeapon is not None:
                self.roundMe.setWeaponUpdate(roundWeapon)
                Debug.log(f"FirstRoundMixin.firstTurn: Weapon({roundWeapon.item.name}) nom prévu par la stratégie.")  # ruff: ignore[E501]
                Registers.set(f"({roundWeapon.item.name}) FirstRoundMixin.firstTurn",f"Weapon({roundWeapon.item.name}) nom prévu par la stratégie.")  # ruff: ignore[E501]
            else:
                Debug.log("FirstRoundMixin.firstTurn: Pas d'arme.")
                Registers.set("FirstRoundMixin.firstTurn", "Pas d'arme.")
        relativeCenter:Cell | None  = self.roundMe.getRelativeCenter()

        if relativeCenter is not None:
            self.roundMe.moveTowardUpdate(relativeCenter)

