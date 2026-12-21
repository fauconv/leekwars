
#############################################################################
# BoardCell
#############################################################################
from __future__ import annotations
from typing import Final, TYPE_CHECKING, Any
if TYPE_CHECKING:
    System: Any
    Fight: Any
    Debug: Any
    Cell: Any
    Field: Any
    Feature: Any
    Effect: Any
    Color: Any
    Registers: Any
    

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
    x:int
    y:int
    isDeadEnd:bool
    isWall:bool

    cell:Cell
    interCellInfo:list[InterCellInfo|None]

    top:BoardCell | None
    bottom:BoardCell | None
    left:BoardCell | None
    right:BoardCell | None
    leftTop:BoardCell | None
    rightTop:BoardCell | None
    leftBottom:BoardCell | None
    rightBottom:BoardCell | None

    ##
    # __init__
    ##
    def __init__(self, x:int, y:int, id:int) -> None:
        """Attention on n initialise pas les neighbors ici, ni les interCellInfo. Il faut appeler init2 droit derriere"""
        self.id = id
        self.x = x
        self.y = y
        self.cell = Field.cellFromXY(x, y)
        self.isDeadEnd = self.isWall = self.cell.obstacle  # O(10)
        
    
    ##
    # init2
    ##
    def init2(self, cellFromXY:dict[int,dict[int,BoardCell]], cells:list[BoardCell], nbCells:int, maxAOERange:int) -> None:
        # creation des voisins
        for direction, xy in BoardCell.XY_DIRECTION.items():
            vx:int = self.x + xy[0]
            vy:int = self.y + xy[1]
            if vx in cellFromXY and vy in cellFromXY[vx]:
                setattr(self, direction, cellFromXY[vx][vy])
            else:
                setattr(self, direction, None)
        #creation des intercells
        self.interCellInfo = [None] * nbCells
        for cellToId in range(self.id+1):
            cellTo:BoardCell = cells[cellToId]
            self.interCellInfo[cellToId] = cellTo.interCellInfo[self.id] = InterCellInfo(self, cellTo, maxAOERange)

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
    cellTo:BoardCell|None   # destination cell
    cellFrom:BoardCell|None # source cell

    ##
    # __init__
    ##
    def __init__(self, cellFrom:BoardCell, cellTo:BoardCell, maxAOERange:int) -> None:
        self.cellFrom = cellFrom
        self.cellTo   = cellTo
        self.distance = cellFrom.cell.distance(cellTo.cell) # O(15) mieux que si calcule a la main
        if self.distance <= maxAOERange and not cellFrom.isWall and not cellTo.isWall:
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