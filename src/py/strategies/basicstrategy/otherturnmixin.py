# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Mixin de basics strategy, gérant les tours sauf  le premier."""

from abc import ABC

from leekwars.src.py.engine import Board
from leekwars.src.py.gamedebug import GD

from .simulationmixin import SimulationMixin


########################################################################################
# OtherTurnMixin
########################################################################################
class OtherTurnMixin(SimulationMixin, ABC):
    """Mixin de basics strategy, gérant les tours sauf  le premier."""

    ##
    # otherTurn
    ##
    def otherTurn(self) -> None:
        """Execute la strategy des tours suivant en utilisant le moteur."""
        self.roundMe = Board.currentRound.roundMe
        self.roundEnemy = Board.currentRound.roundEnemies[self.boardEnemy.entity]

        GD.addOperation("init board")

        self.simulation()
        if self.isInstaKill():
            self.instaKill()
            return

        if self.isPoisonned():
            self.antidote()
        if self.isHitNRun():
            self.hitNRun()
            self.heal()
            self.setPrepareMode()
            return

        if self.isFightable():
            if self.isHideable() and (not self.isPrepared() or self.isInjured()):
                self.hide()
                self.heal()
                self.setPrepareMode()
                return

            self.attack()
            return

        self.moveAway()

    ##
    # isInstaKill
    ##
    def isInstaKill(self) -> bool:
        """Peut on insta kill ?

        Returns:
            false
        """
        return False

    ##
    # instaKill
    ##
    def instaKill(self) -> None:
        """Tu le joueur qu'on peut insta kill."""
        print("INSTAKILL")

    ##
    # isPoisonned
    ##
    def isPoisonned(self) -> bool:
        """Suis je empoisonné ?

        Returns:
            false
        """
        return False

    ##
    # antidote
    ##
    def antidote(self) -> None:
        print("ANTIDOTE")

    ##
    # isHitNRun
    ##
    def isHitNRun(self) -> bool:
        """Puis je tirer et m enfuir ?

        Returns:
            false
        """
        return False

    ##
    # hitNRun
    ##
    def hitNRun(self) -> None:
        print("HITNRUN")

    ##
    # heal
    ##
    def heal(self) -> None:
        print("HEAL")

    ##
    # setPrepareMode
    ##
    def setPrepareMode(self) -> None:
        print("SET PREPARE MODE")

    ##
    # isFightable
    ##
    def isFightable(self) -> bool:
        return False

    ##
    # isHideable
    ##
    def isHideable(self) -> bool:
        return False

    ##
    # isPrepared
    ##
    def isPrepared(self) -> bool:
        return False

    ##
    # isInjured
    ##
    def isInjured(self) -> bool:
        return False

    ##
    # hide
    ##
    def hide(self) -> None:
        print("HIDE")

    ##
    # attack
    ##
    def attack(self) -> None:
        print("ATTACK")

    ##
    # moveAway
    ##
    def moveAway(self) -> None:
        print("MOVE AWAY")
