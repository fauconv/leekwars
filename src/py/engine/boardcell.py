# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Cellule du plateau de jeu."""

from __future__ import annotations

from typing import TYPE_CHECKING, Final, overload

from .relativecell import RelativeCell

if TYPE_CHECKING:
    from .tool import Tool


########################################################################################
# BoardCell
########################################################################################
class BoardCell:
    """Encapsule Cell pour le calcul des voisins."""

    XY_DIRECTION:Final[dict[str,tuple[int,int]]] = {
        "top":(0,-1),
        "bottom":(0,1),
        "left":(-1,0),
        "right":(1,0),
        "leftTop":(-1,-1),
        "rightTop":(1,-1),
        "leftBottom":(-1,1),
        "rightBottom":(1,1)
    }

    LINE_DIRECTION:Final[list[str]] = [
        "top",
        "bottom",
        "left",
        "right",
    ]

    DIAG_DIRECTION:Final[list[str]] = [
        "leftTop",
        "rightTop",
        "leftBottom",
        "rightBottom"
    ]

    id:int
    x:int
    y:int
    isDeadEnd:bool
    isWall:bool

    cell:Cell
    interCellInfo:list[InterCellInfo]

    neighbors:dict[str,BoardCell]

    ##
    # __init__
    ##
    def __init__(self,
                 x:int,
                 y:int,
                 cellId:int,
                 nbCells:int,
                 interCellNone:InterCellInfo) -> None:
        """Premiere partie de l'initialisation d'une cellule du plateau de jeu.

        Attention on n initialise pas les neighbors ici, ni les interCellInfo.
        Il faut appeler init2 droit derriere.
        """
        self.id = cellId
        self.x = x
        self.y = y
        self.cell = Field.cellFromXY(x, y)
        self.isDeadEnd = self.isWall = self.cell.obstacle  # O(10)
        self.neighbors = {}
        self.interCellInfo = [interCellNone] * nbCells

    ##
    # init
    ##
    def init(self,
             cellFromXY:dict[tuple[int, int],BoardCell], cells:list[BoardCell],
             maxAOERange:int) -> None:
        """Deuxieme partie de l'initialisation d'une cellule du plateau de jeu."""
        # creation des voisins
        for direction, xy in BoardCell.XY_DIRECTION.items():
            vx:int = self.x + xy[0]
            vy:int = self.y + xy[1]
            if (vx,vy) in cellFromXY:
                self.neighbors[direction] = cellFromXY[vx,vy]
        # creation des intercells
        if not self.isWall:
            for cellToId in range(self.id + 1):
                cellTo:BoardCell = cells[cellToId]
                if not cellTo.isWall:
                    self.interCellInfo[cellToId] = cellTo.interCellInfo[self.id] = InterCellInfo(maxAOERange, self, cellTo)  # ruff: ignore[E501]

    ##
    # getTrajectory
    ##
    def getTrajectory(self, endCell:BoardCell) -> list[BoardCell]:
        """Retourne la liste des cellules entre self et endCell.

        La cellule self et endCell ne sont pas incluses dans la liste.

        Returns:
            Une liste de BoardCell entre self et endCell.
        """
        from .board import Board
        x2:int = endCell.x
        y2:int = endCell.y
        dx:int = x2 - self.x
        dy:int = y2 - self.y
        incX:int = 1
        incY:int = 1
        ret:list[BoardCell] = []

        if self.y > y2:
            incY = -1
            dy = self.y - y2
        if self.x > x2:
            incX = -1
        if abs(dy) > abs(dx):
            rap:float = (x2 - self.x) / (y2 - self.y)
            ret.extend(Board.boardCellFromXY[round((newY - self.y) * rap + self.x),
                                             newY]
                       for newY in range(self.y + incY, y2, incY))
        elif dx != 0:
            rap:float = (y2 - self.y) / (x2 - self.x)
            ret.extend(Board.boardCellFromXY[newX,
                                             round((newX - self.x) * rap + self.y)]
                       for newX in range(self.x + incX, x2, incX))

        return ret

    ##
    # getRelativeCells
    ##
    def getRelativeCells(self, tools:list[Tool]) -> dict[int,RelativeCell]:
        """Determine les cellules que l on peut viser pour atteindre self.

        Ne verifie pas que le tool peut atteindre la cellule visee.

        Args:
            tools : la liste des tools dont on veut les relativeCells

        Returns:
            La liste des relativeCells
        """
        ret:dict[int,RelativeCell] = {}

        # je ne test pas si self est un mur car ca ne peut pas en etre un

        for tool in tools:
            # cas des monocibles : je vise directement le poireau
            self.__addRelativeCell(ret, self, tool, 1.0)

            if tool.isAOE:
                match tool.AOELaunchType:
                    case Item.LaunchType.CIRCLE:
                        pass
                    case Item.LaunchType.DIAGONAL:
                        pass
                    case Item.LaunchType.LINE:
                        pass
                    case _:  #  Tool.LAUNCH_TYPE_SQUARE

                

        # TODO: tout
        return ret

    ##
    # __addRelativeCell
    ##
    def __addRelativeCell(self, ret:dict[int,RelativeCell], reachableCell:BoardCell,
                          tool:Tool, percent:float) -> None:
        """Macro pour getRelativeCells."""
        if reachableCell.id in ret:
            ret[reachableCell.id].tools[tool] = tool
        else:
            ret[reachableCell.id] = RelativeCell(reachableCell, percent, self, {tool:tool})

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[DOC201]
        return f"{self.__class__.__name__}: {{ id:{self.id} x:{self.x} y:{self.y} isWall:{self.isWall} }}"  # ruff: ignore[E501]


########################################################################################
# InterCellInfo
########################################################################################
class InterCellInfo:
    """Informations entre 2 cellules."""

    distance:int   # distance entre 2 cellule
    isInline:bool  # les 2 cellule sont sur la meme ligne
    isDiag:bool    # les 2 cellule sont sur la meme diagonale

    ##
    # __init__
    ##
    @overload
    def __init__(self, maxAOERange: int) -> None: ...
    @overload
    def __init__(self,
                 maxAOERange: int,
                 cellFrom: BoardCell,
                 cellTo: BoardCell) -> None: ...

    def __init__(self,
                 maxAOERange:int,
                 cellFrom:BoardCell | None = None,
                 cellTo:BoardCell | None = None) -> None:
        """Constructeur."""
        if cellFrom is None or cellTo is None:
            self.distance = maxAOERange  # = MAX_DISTANCE
            self.isDiag = False
            self.isInline = False
        else:
            self.distance = cellFrom.cell.distance(cellTo.cell)
            if self.distance <= maxAOERange:
                self.isInline = cellFrom.cell.onSameLine(cellTo.cell)
                self.isDiag = (abs(cellFrom.x - cellTo.x) == abs(cellFrom.y - cellTo.y))
            else:
                self.isInline = False
                self.isDiag = False

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[DOC201]
        return f"{self.__class__.__name__} : ({self.distance})"
