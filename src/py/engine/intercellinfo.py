
#############################################################################
# InterCellInfo
# information entre 2 cellules
#############################################################################
from typing import Any
class InterCellInfo:
    
    distance:int  # distance entre 2 cellule
    isInline:bool # les 2 cellule sont sur la meme ligne
    isDiag:bool   # les 2 cellule sont sur la meme diagonale
    cellTo:Any    # (BoarCell) destination cell TODO: voir si on peut importer BoardCell pour typer comme il faut
    cellFrom:Any  # (BoarCell) source cell

    ##
    # __init__
    ##
    def __init__(self, cellFrom:Any = None, cellTo:Any = None) -> None:
        if cellFrom is None or cellTo is None:
            from board import _Board # lazy import seulement en python >=3.15
            self.distance = _Board.MAX_DISTANCE
            self.isInline = False
            self.isDiag = False
        else:
            from board import Board # lazy import seulement en python >=3.15
            self.cellFrom = cellFrom
            self.cellTo   = cellTo
            self.distance = cellFrom.cellDistance(cellTo) # 15 ops
            if self.distance <= Board.maxAOERange and not cellFrom.isWall and not cellTo.isWall:
                self.isInline = (cellFrom.x == cellTo.x or cellFrom.y == cellTo.y)
                self.isDiag = (abs(cellFrom.x-cellTo.x) == abs(cellFrom.y-cellTo.y))
            else :
                isInline = False
                isDiag = False

    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__} : ({self.cellFrom.id}<->{self.cellTo.id}:{self.distance})"
