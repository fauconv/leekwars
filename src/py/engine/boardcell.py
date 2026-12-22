
#############################################################################
# BoardCell
#############################################################################
from __future__ import annotations
from typing import Final, overload
    

class BoardCell:
    """encapsule Cell pour le calcul des voisins"""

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

    id:int # attention self.id != Cell.id
    realId:int # realId = Cell.id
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
    def __init__(self, x:int, y:int, id:int, nbCells:int, interCellNone:InterCellInfo) -> None:
        """Attention on n initialise pas les neighbors ici, ni les interCellInfo. Il faut appeler init2 droit derriere"""
        self.id = id
        self.x = x
        self.y = y
        self.cell = Field.cellFromXY(x, y)
        self.realId = self.cell.id
        self.isDeadEnd = self.isWall = self.cell.obstacle  # O(10)
        self.neighbors = {}
        self.interCellInfo = [interCellNone] * nbCells

        
    
    ##
    # init2
    ##
    def init2(self, cellFromXY:dict[tuple[int, int], BoardCell], cells:list[BoardCell], maxAOERange:int) -> None:
        # creation des voisins
        for direction, xy in BoardCell.XY_DIRECTION.items():
            vx:int = self.x + xy[0]
            vy:int = self.y + xy[1]
            if (vx,vy) in cellFromXY:
                self.neighbors[direction] = cellFromXY[vx,vy]
        #creation des intercells
        if not self.isWall:
            for cellToId in range(self.id+1):
                cellTo:BoardCell = cells[cellToId]
                if not cellTo.isWall:
                    self.interCellInfo[cellToId] = cellTo.interCellInfo[self.id] = InterCellInfo(maxAOERange, self, cellTo)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: "+"{"+f"id:{self.id} x:{self.x} y:{self.y} isWall:{self.isWall}"+"}"

#############################################################################
# InterCellInfo
#############################################################################
class InterCellInfo:
    """Informations entre 2 cellules"""

    distance:int  # distance entre 2 cellule
    isInline:bool # les 2 cellule sont sur la meme ligne
    isDiag:bool   # les 2 cellule sont sur la meme diagonale

    ##
    # __init__
    ##
    @overload
    def __init__(self, maxAOERange: int) -> None: ...
    @overload
    def __init__(self, maxAOERange: int, cellFrom: BoardCell, cellTo: BoardCell) -> None: ...

    def __init__(self, maxAOERange:int, cellFrom:BoardCell|None = None, cellTo:BoardCell|None = None) -> None:
        if cellFrom is None or cellTo is None:
            self.distance = maxAOERange # = MAX_DISTANCE
            self.isDiag = False
            self.isInline = False
        else:
            self.distance = cellFrom.cell.distance(cellTo.cell) # O(15) mieux que si calcule a la main
            if self.distance <= maxAOERange:
                self.isInline = cellFrom.cell.onSameLine(cellTo.cell) # O(15) mieux que si calcule a la main
                self.isDiag = (abs(cellFrom.x-cellTo.x) == abs(cellFrom.y-cellTo.y))
            else :
                self.isInline = False
                self.isDiag = False

    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__} : ({self.distance})"