# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""mixin de basics strategy, gérant le premier tour."""

from leekwars.src.py.engine import Board, BoardEnemy, RoundEnemy, RoundMe


#############################################################################
# FirstRoundMixin
#############################################################################
class FirstRoundMixin:
    """mixin de basics strategy, gérant le premier tour."""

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
        myEntity:Me = Board.me.entity
