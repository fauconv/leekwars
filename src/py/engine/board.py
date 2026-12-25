# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Plateau du jeu."""

from typing import Final

from .boardcell import BoardCell, InterCellInfo
from .boardleek import BoardAllie, BoardEnemy, BoardMe
from .round.round import RealRound, Round, SimulatedRound


########################################################################################
# _Board
# TODO: cas des summons
########################################################################################
class _Board:
    """Plateau du jeu."""

    MAX_DISTANCE:Final[int] = 35  # 2*17+1
    MAX_COORD:Final[int] = 18
    MIN_COORD:Final[int] = -17
    NB_CELLS:Final[int] = 613  # 35*35/2+0.5

    boardCellFromXY:dict[tuple[int, int], BoardCell]
    firstRound:bool
    secondRound:bool
    maxAOERange:int
    boardCells:list[BoardCell]
    centerBoardCell:BoardCell

    me:BoardMe
    myId:int
    myTurnOrder:int
    boardEnemies:dict[int,BoardEnemy]
    boardAllies:dict[int,BoardAllie]

    currentRound:RealRound
    previousRounds:list[Round]

    ##
    # __init__
    ##
    def __init__(self) -> None:

        self.firstRound = True
        self.secondRound = False
        self.boardCells = []
        self.boardCellFromXY = {}

        # creation de me
        # attention me.id = 0 != me.entity.id
        self.me = BoardMe()
        self.myId = self.me.id
        self.myTurnOrder = self.me.turnOrder
        self.maxAOERange = self.me.maxAOERange

        # creation des Ennemies
        # attention BoardEnemy.id = 0 != BoardEnemy.entity.id
        ens:list[Entity] = Fight.getAliveEnemies()
        self.boardEnemies = {}
        for en in ens:
            leek:BoardEnemy = BoardEnemy(en,self.myTurnOrder)
            self.boardEnemies[leek.id] = leek
            self.maxAOERange = max(self.maxAOERange, leek.maxAOERange)

        # creation des Allies
        # attention BoardAllie.id = 0 != BoardAllie.entity.id
        ens = Fight.getAliveAllies()
        self.boardAllies = {}
        for en in ens:
            allie:BoardAllie = BoardAllie(en,self.myTurnOrder)
            self.boardAllies[allie.id] = allie

        # creation des cells
        interCellNone:InterCellInfo = InterCellInfo(_Board.MAX_DISTANCE)
        for cellId in range(_Board.NB_CELLS):
            mod18:int = (cellId % _Board.MAX_DISTANCE) % _Board.MAX_COORD
            x:int = mod18 - (_Board.NB_CELLS + 1 - cellId) // _Board.MAX_DISTANCE
            y:int = cellId // _Board.MAX_DISTANCE - mod18
            boardCell:BoardCell = BoardCell(x, y, cellId, _Board.NB_CELLS,
                                            interCellNone)
            self.boardCells.append(boardCell)
            self.boardCellFromXY[x, y] = boardCell

        # calcul des voisins et des interCell
        for cellFrom in self.boardCells:
            cellFrom.init(self.boardCellFromXY, self.boardCells, self.maxAOERange)

        self.centerBoardCell = self.boardCellFromXY[0,0]

        # calcul des deadEnd
        deadEndLoop:bool = True
        while deadEndLoop:
            deadEndLoop = False
            for cell in self.boardCells:
                if cell.isDeadEnd:
                    continue
                deadCount:int = 0
                for direction in BoardCell.LINE_DIRECTION:
                    if (direction not in cell.neighbors
                        or cell.neighbors[direction].isDeadEnd):
                        deadCount += 1
                if deadCount >= 3:  # ruff: ignore[PLR2004]
                    cell.isDeadEnd = True
                    deadEndLoop = True

        # RealRound
        self.currentRound = RealRound(self)
        self.previousRounds = [SimulatedRound(self, self.currentRound)]

    ##
    # update()
    ##
    def update(self) -> None:
        """A appeler a chaque tour sauf au premier tour."""
        self.previousRounds.append(self.currentRound)
        self.currentRound = RealRound(self, self.currentRound, self.previousRounds[-2])

    ##
    # clean()
    ##
    def clean(self) -> None:
        """A appeler en fin de tour pour nettoyer le board."""
        if self.firstRound:
            self.firstRound = False
            self.secondRound = True
        else:
            self.secondRound = False
        pass  # TODO: netoyer le cache des intercell


########################################################################################
# singleton Board
########################################################################################
Board:_Board = _Board()
