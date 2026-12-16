
#############################################################################
# InterCellInfo
# information entre 2 cellules
#############################################################################
class InterCellInfo:
    """
        distance = distance entre 2 cellule
        isInline = les 2 cellule sont sur la meme ligne
        isDiag   = les 2 cellule sont sur la meme diagonale
        cellTo   = destination cell
        cellFrom = source cell
    """

    ##
    # __init__
    ##
    def __init__(self, cellFrom = None, cellTo = None):
        from board import Board # lazy import seulement en python >=3.15
        if cellFrom is None or cellTo is None:
            self.distance = Board.MAX_DISTANCE
            self.isInline = False
            self.isDiag = False
        else:
            self.cellFrom = cellFrom
            self.cellTo   = cellTo
            self.distance = cellFrom.getCellDistance(cellTo) # 15 ops
            if self.distance <= Board.maxAOERange and not cellFrom.isWall and not cellTo.isWall:
                self.isInline = (cellFrom.x == cellTo.x or cellFrom.y == cellTo.y)
                self.isDiag = (abs(cellFrom.x-cellTo.x) == abs(cellFrom.y-cellTo.y))
            else :
                isInline = False
                isDiag = False

    ##
    # __str__
    ##
    def __str__(self):
        return self.__class__.__name__ + ":("+str(self.cellFrom.id)+"<->"+str(self.cellTo.id)+":"+str(self.distance)+")"
