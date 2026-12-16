#############################################################################
# InterCellInfo
# information entre 2 cellules
#############################################################################
class InterCellInfo:
    
    distance:int  # distance entre 2 cellule
    isInline:bool # les 2 cellule sont sur la meme ligne
    isDiag:bool   # les 2 cellule sont sur la meme diagonale
    cellTo:Cell|None   # destination cell
    cellFrom:Cell|None # source cell

    ##
    # __init__
    ##
    def __init__(self, cellFrom:Cell|None = None, cellTo:Cell|None = None) -> None:
        if cellFrom is None or cellTo is None:
            from .board import _Board # lazy import seulement en python >=3.15
            self.distance = _Board.MAX_DISTANCE
            self.isInline = False
            self.isDiag = False
            self.cellFrom = cellFrom
            self.cellTo   = cellTo
        else:
            from .board import Board # lazy import seulement en python >=3.15
            self.cellFrom = cellFrom
            self.cellTo   = cellTo
            self.distance = cellFrom.distance(cellTo) # 15 ops
            if self.distance <= Board.maxAOERange:
                self.isInline = (cellFrom.x == cellTo.x or cellFrom.y == cellTo.y)
                self.isDiag = (abs(cellFrom.x-cellTo.x) == abs(cellFrom.y-cellTo.y))
            else :
                isInline = False
                isDiag = False

    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__} : ({self.distance})"
