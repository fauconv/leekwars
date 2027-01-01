# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026-2027 FauconV

"""Script python qui initialise le moteur et choisi la strategie."""
from leekwars.src.py.engine import Board, DefaultStrategy, Strategy
from leekwars.src.py.gamedebug import GD

# BoardEffect.checkData()  # test l integrite du code par rapport au nouveaute du jeu

strategy:Strategy = DefaultStrategy()

##
# strategies
##
from leekwars.src.py.strategies.basicstrategy import BasicStrategy  # ruff: ignore[module-import-not-at-top-of-file]

if BasicStrategy.isValide():
    strategy = BasicStrategy()

##
# display deadEnd
##
Debug.mark([cell.id for cell in Board.boardCells if cell.isDeadEnd],Color.BROWN,1)


##
# turn
##
def turn() -> None:
    """Pour chaque tour. Hook de Leekwars."""
    if Board.isFirstRound:
        strategy.firstTurn()
    else:
        Board.update()
        strategy.otherTurn()
    Board.clean()
    GD.display()
