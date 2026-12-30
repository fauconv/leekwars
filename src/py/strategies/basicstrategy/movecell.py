# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Une cellule ou le owner peut aller ce tour."""

from leekwars.src.py.engine import (
    Board,
    BoardCell,
    RelativeCell,
    RoundLeek,
    Tool,
)


########################################################################################
# MoveCell
########################################################################################
class MoveCell:
    """Une cellule ou le owner peut aller ce tour."""

    myCell:BoardCell
    distanceToCenter:int
    distanceToEnemy:int
    simulations:dict[int,RoundLeek]  # comment on arrive a cette cell = 
    # un roundLeek avec ses actions
    myRelativeCells:dict[int,RelativeCell]  # les relativeCells de la moveCell
    enemyRelativeCells:dict[int,RelativeCell]  # les relativeCells atteignable depuis moveCell

    ##
    # __init__
    ##
    def __init__(self,
                 boardCell:BoardCell,
                 simsList:dict[int, RoundLeek],
                 enemyCellId:int,
                 enemyTools:list[Tool],
                 enemyRelativeCells:dict[int,RelativeCell]
                ) -> None:
        """Constructeur.

        Args:
            boardCell : la cell de la moveCell
            simsList : la liste des leek qui arrive a cette cell avec leurs actions
            enemyCellId : l id de la cell ou est l enemy
            enemyTools:  TODO
            enemyRelativeCells: TODO
        """
        self.myCell = boardCell
        self.simulations = simsList
        self.distanceToCenter = boardCell.interCellInfo[Board.CENTER_CELL_ID].distance
        self.distanceToEnemy = boardCell.interCellInfo[enemyCellId].distance

        self.myRelativeCells = boardCell.getRelativeCells(enemyTools)
        # je filtre les enemyRelativeCells
        # pour ne garder que les atteignables
