# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

from typing import Self

from leekwars.src.py.engine import (
    Board, 
    BoardEffect, 
    BoardEnemy, 
    RoundEnemy, 
    RoundMe,
    Strategy,
)
from leekwars.src.py.gamedebug import GD
from leekwars.src.py.utils.functions import dictfirst


#############################################################################
# BasicStrategy
#############################################################################
class BasicStrategy(Strategy):
    """Implementation d'une strategie simple."""

    boardEnemy:BoardEnemy

    ##
    # isValide
    ##
    @classmethod
    def isValide(cls: type[Self]) -> bool:
        """Refuse les matchs avec plus de 2 jours ou avec des BULB.

        Returns:
            True si la stratégie est utilisable pour ce combat.
        """
        if len(Board.boardEnemies) > 1:
            return False
        en:BoardEnemy | None = dictfirst(Board.boardEnemies)
        return en is not None and not en.toolsByCategory[BoardEffect.Category.BULB]

    ##
    # __init__
    ##
    def __init__(self) -> None:
        """Initiation de la strategie."""
        en:BoardEnemy | None = dictfirst(Board.boardEnemies)
        if en is not None:  # toujours vrai en debut de partie
            self.boardEnemy = en

    ##
    # apply
    ##
    def apply(self) -> None:
        """Execute la strategy en utilisant le moteur."""
        roundMe:RoundMe = Board.currentRound.roundMe
        roundEnemy:RoundEnemy = Board.currentRound.roundEnemies[self.boardEnemy.id]
        myCurrentCellId:int = roundMe.currentCellId
        enemyCurrentCellId:int = roundEnemy.currentCellId
        myEntity:Me = Board.me.entity
