
#############################################################################
# BoardCell
# information entre 2 cellules
#############################################################################
from __future__ import annotations
from typing import Any
from abc import ABC
class BoardCell(ABC):

    id:int
    x:int
    y:int
    isDeadEnd:bool
    isWall:bool
    
    top:BoardCell | None
    bottom:BoardCell | None
    left:BoardCell | None
    right:BoardCell | None
    leftTop:BoardCell | None
    rightTop:BoardCell | None
    leftBottom:BoardCell | None
    rightBottom:BoardCell | None
    
    interCellInfo:list[Any] # list[InterCellInfo] TODO: voir si on peut importer intercellinfo

    ##
    # __init__
    ##
    def __init__(self, cellId, x, y, interCellInfoNull):
        from .board import _Board  # lazy import seulement en python >=3.15
        self.id = cellId
        self.x = x
        self.y = y
        self.interCellInfo = [interCellInfoNull] * _Board.NB_CELLS # ici on est en O(5), c est pas normal
        self.isWall = False
        self.isDeadEnd = False

    ##
    # __str__
    ##
    def __str__(self):
        return f"{self.__class__.__name__}: "+"{"+f" id:{self.id} x:{self.x} y:{self.y} isWall:{self.isWall}"+"}"

############################################################################
# FreeCell
############################################################################
class FreeCell(BoardCell):
  
    def __init__(self, cellId, x, y, interCellInfoNull):
        super().__init__(cellId, x, y, interCellInfoNull)
    


############################################################################
# Wall
############################################################################
class Wall(BoardCell):
  
    def __init__(self, cellId, x, y, interCellInfoNull):
        super().__init__(cellId, x, y, interCellInfoNull)
        isWall = True
        isDeadEnd = True
