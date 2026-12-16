
#############################################################################
# BoardCell
# information entre 2 cellules
#############################################################################
from __future__ import annotations
from .intercellinfo import InterCellInfo
from typing import Final

class BoardCell:

    x:int
    y:int
    isDeadEnd:bool
    isWall:bool
    cell:Cell
    interCellInfo:dict[int,dict[int,InterCellInfo]]
    
    top:BoardCell | None
    bottom:BoardCell | None
    left:BoardCell | None
    right:BoardCell | None
    leftTop:BoardCell | None
    rightTop:BoardCell | None
    leftBottom:BoardCell | None
    rightBottom:BoardCell | None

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

    ##
    # __init__
    ##
    def __init__(self, x:int, y:int, interCellNull:InterCellInfo):
        self.x = x
        self.y = y
        self.cell = Field.cellFromXY(x, y)
        self.isDeadEnd = self.isWall = self.cell.obstacle  # O(10)
        self.interCellInfo = {}
        from .board import _Board # lazy import seulement en python >=3.15
        for x in range(_Board.MIN_COORD,_Board.MAX_COORD):
            self.interCellInfo[x] = {}
            for y in range(_Board.MIN_COORD+abs(x),_Board.MAX_COORD-abs(x)):
                self.interCellInfo[x][y] = interCellNull

    ##
    # __str__
    ##
    def __str__(self):
        return f"{self.__class__.__name__}: "+"{"+f" x:{self.x} y:{self.y} isWall:{self.isWall}"+"}"
