# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Mixin de basics strategy, gérant le premier tour."""

from abc import ABC

from leekwars.src.py.engine import Board, RoundWeapon, dictfirst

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
        weapon:RoundWeapon | None = None
        if (self.boardEnemy.maxWeaponRange <= Weapon.shotgun.maxRange and
            Weapon.shotgun in self.roundMe.roundWeapons):
            weapon = self.roundMe.roundWeapons[Weapon.shotgun]
        elif Weapon.magnum in self.roundMe.roundWeapons:
            weapon = self.roundMe.roundWeapons[Weapon.magnum]

        if weapon is not None:
            weapon.setWeaponUpdate()
        else:
            weapon = dictfirst(self.roundMe.roundWeapons)
            if weapon is not None:
                weapon.setWeaponUpdate()
                Debug.log(f"FirstRoundMixin.firstTurn: Weapon({weapon.item.name}) nom prévu par la stratégie.")  # ruff: ignore[line-too-long]
                Registers.set(f"Weapon({weapon.item.name}) nom prévu par la stratégie.", "FirstRoundMixin.firstTurn")  # ruff: ignore[line-too-long]
            else:
                Debug.log("FirstRoundMixin.firstTurn: Pas d'arme.")
                Registers.set("Pas d'arme.", "FirstRoundMixin.firstTurn")
        relativeCenter:Cell | None  = self.roundMe.getRelativeCenter()

        if relativeCenter is not None:
            self.roundMe.moveTowardUpdate(relativeCenter)
