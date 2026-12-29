# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Cellule du plateau de jeu."""

from __future__ import annotations

from typing import TYPE_CHECKING, Final, overload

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

    HEIGHT_DIRECTION:Final[list[str]] = [
        "top",
        "bottom"
    ]

    WIDTH_DIRECTION:Final[list[str]] = [
        "left",
        "right"
    ]

    AOE_DEC_LINE_FACTOR:Final[float] = 0.2
    AOE_DEC_DIAG_FACTOR:Final[float] = 0.4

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
                    self.interCellInfo[cellToId] = cellTo.interCellInfo[self.id] = InterCellInfo(maxAOERange, self, cellTo)  # ruff: ignore[line-too-long]

    ##
    # getTrajectory
    ##
    def getTrajectory(self, endCell:BoardCell) -> list[BoardCell]:
        """Retourne la liste des cellules entre self et endCell.

        La cellule self et endCell ne sont pas incluses dans la liste.

        Returns:
            Une liste de BoardCell entre self et endCell.
        """
        from .board import Board  # ruff: ignore[import-outside-top-level]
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
            if self.id in ret:
                ret[self.id].tools[tool] = tool
            else:
                ret[self.id] = RelativeCell(self, 1.0, self, {tool:tool})

            if tool.isAOE:
                match tool.AOELaunchType:
                    case Item.LaunchType.CIRCLE:
                        self.__addCircleRelativeCells(ret, tool)
                    case Item.LaunchType.DIAGONAL:
                        for direction in BoardCell.DIAG_DIRECTION:
                            self.__addRelativeLine(
                                ret, self, direction, tool, tool.AOERange,
                                BoardCell.AOE_DEC_DIAG_FACTOR)
                    case Item.LaunchType.LINE:
                        for direction in BoardCell.LINE_DIRECTION:
                            self.__addRelativeLine(
                                ret, self, direction, tool, tool.AOERange,
                                BoardCell.AOE_DEC_LINE_FACTOR)
                    case _:  # Tool.LAUNCH_TYPE_SQUARE
                        self.__addSquareRelativeCells(ret, tool)
        return ret

    ##
    # __addCircleRelativeCells
    ##
    def __addCircleRelativeCells(self, ret:dict[int,RelativeCell],
                                 tool:Tool) -> None:
        """Ajoute les cellules atteignables par une zone circulaire."""
        for direction in BoardCell.HEIGHT_DIRECTION:
            self.__addRelativeLine(
                ret, self, direction, tool, tool.AOERange,
                BoardCell.AOE_DEC_LINE_FACTOR)

        for direction in BoardCell.WIDTH_DIRECTION:
            reachableCell:BoardCell | None = self
            percent:float = 1.0
            for i in range(tool.AOERange, 0, -1):
                reachableCell = self.__addRelativeLine(
                    ret, reachableCell, direction, tool, 1,
                    BoardCell.AOE_DEC_LINE_FACTOR)
                if reachableCell is None:
                    break
                percent -= BoardCell.AOE_DEC_LINE_FACTOR
                for direction2 in BoardCell.HEIGHT_DIRECTION:
                    self.__addRelativeLine(
                        ret, reachableCell, direction2, tool, i - 1,
                        BoardCell.AOE_DEC_LINE_FACTOR, percent)

    ##
    # __addSquareRelativeCells
    ##
    def __addSquareRelativeCells(self, ret:dict[int,RelativeCell],
                                 tool:Tool) -> None:
        """Ajoute les cellules atteignables par une zone carree."""
        for direction in BoardCell.HEIGHT_DIRECTION:
            self.__addRelativeLine(
                ret, self, direction, tool, tool.AOERange,
                BoardCell.AOE_DEC_LINE_FACTOR)

        for direction in BoardCell.WIDTH_DIRECTION:
            reachableCell:BoardCell | None = self
            for _ in range(tool.AOERange):
                reachableCell = self.__addRelativeLine(
                    ret, reachableCell, direction, tool, 1,
                    BoardCell.AOE_DEC_LINE_FACTOR)
                if reachableCell is None:
                    break
                for direction2 in BoardCell.HEIGHT_DIRECTION:
                    self.__addRelativeLine(
                        ret, reachableCell, direction2, tool, tool.AOERange,
                        BoardCell.AOE_DEC_LINE_FACTOR)

    ##
    # __addRelativeLine
    ##
    def __addRelativeLine(self,
                          ret:dict[int,RelativeCell],
                          reachableCell:BoardCell | None,
                          direction:str,
                          tool:Tool,
                          steps:int,
                          factor:float,
                          percent:float = 1.0) -> BoardCell | None:
        """Ajoute une ligne de cellules atteignables.

        Returns:
            La derniere cellule atteinte.
        """
        for _ in range(steps):
            percent -= factor
            if reachableCell is None:
                return None
            reachableCell = reachableCell.neighbors.get(direction)
            if reachableCell is None or reachableCell.isWall:
                return None
            if reachableCell.id in ret:
                ret[reachableCell.id].tools[tool] = tool
            else:
                ret[reachableCell.id] = RelativeCell(
                    reachableCell, percent, self, {tool:tool})
        return reachableCell

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: {{ id:{self.id} x:{self.x} y:{self.y} isWall:{self.isWall} }}"  # ruff: ignore[line-too-long]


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
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__} : ({self.distance})"


########################################################################################
# RelativeCell
########################################################################################
class RelativeCell:
    """Cellule relative a une target.

    Une targetCell est une cellule qui contient un poireau.
    une RelativeCell est une cellule qui peut etre visé par une des armes.
    de tools et toucher la targetCell via l'AOE.
    """
    cell:BoardCell        # la cellule vise
    AoE:float
    targetCell:BoardCell  # la cellule qui contient vraiment le poireau cible
    tools:dict[Tool,Tool]  # on doit mettre un dict pour s'assurer de l unicité

    ##
    # __init__
    ##
    def __init__(self, cell:BoardCell, AoE:float, targetCell:BoardCell,
                 tools:dict[Tool, Tool]) -> None:
        """Attention le tableau tools n'est pas copie."""
        self.cell = cell
        self.AoE = AoE
        self.targetCell = targetCell
        self.tools = tools

