
#############################################################################
# Board
# singleton Board
#############################################################################
from typing import Any, Final
from .boardcell import BoardCell, InterCellInfo
from .boardleek import BoardMe, BoardLeek
from leekwars.src.py.gamedebug import *

class _Board:
    """Plateau du jeu"""

    MAX_DISTANCE:Final[int]   = 35 # 2*17+1
    MAX_COORD:Final[int]      = 18
    MIN_COORD:Final[int]      = -17
    NB_CELLS:Final[int]       = 613 # 35*35/2+0.5

    cellFromXY:dict[int,dict[int,BoardCell]]
    firstRound:bool
    secondRound:bool
    maxAOERange:int
    cells:list[BoardCell]
    centerCell:BoardCell

    me:BoardMe
    myTurnOrder:int
    leeks:list[BoardLeek]

    """
    currentRound:Any #(RealRound)
    previousRounds:list[Any] # (list[RealRound])
    enemies:list[Any]   # (list[Ennemy])
    allies:list[Any]    # (list[Allie])
    """

    ##
    # __init__
    ##
    def __init__(self) -> None:
        
        self.firstRound = True
        self.secondRound = False
        self.cells = []
        self.cellFromXY = {}

        # creation de me
        self.me    = BoardMe()
        self.myTurnOrder = self.me.turnOrder
        self.leeks = [self.me]
        self.maxAOERange = self.me.maxAOERange

        # creation des cells
        compteur:int = 0
        for x in range(self.MIN_COORD,self.MAX_COORD):
            self.cellFromXY[x] = {}
            for y in range(self.MIN_COORD+abs(x),self.MAX_COORD-abs(x)):
                self.cells.append(BoardCell(x, y, compteur))
                self.cellFromXY[x][y] = self.cells[compteur]
                compteur+=1
        
        self.centerCell = self.cellFromXY[0][0]

        for cellFromId, cellFrom in enumerate(self.cells):

            #calcul des voisins     
            for direction, xy in BoardCell.XY_DIRECTION.items():
                vx:int = cellFrom.x + xy[0]
                vy:int = cellFrom.y + xy[1]
                if vx in self.cellFromXY and vy in self.cellFromXY[vx]:
                    setattr(cellFrom, direction, self.cellFromXY[vx][vy])
                else:
                    setattr(cellFrom, direction, None)

            #creation des interCell
            cellFrom.interCellInfo = [None] * self.NB_CELLS
            for cellToId in range(cellFromId+1):
                cellTo:BoardCell = self.cells[cellToId]
                cellFrom.interCellInfo[cellToId] = cellTo.interCellInfo[cellFromId] = InterCellInfo(cellFrom, cellTo, self.maxAOERange)

        ## calcul des deadEnd
        deadEndLoop:bool = True
        while(deadEndLoop):
            deadEndLoop = False
            for cell in self.cells:
                if cell.isDeadEnd:
                    continue
                deadCount:int = 0
                for direction in BoardCell.LINE_DIRECTION:
                    voisin = getattr(cell,direction)
                    if not voisin or voisin.isDeadEnd:
                        deadCount +=1
                if deadCount >= 3:
                    cell.isDeadEnd = True
                    deadEndLoop = True
          

    ##
    # update()
    ##
    def update(self) -> None:
        "a appeler a chaque tour sauf au premier tour"
    
    ##
    # clean()
    ##
    def clean(self) -> None:
        "a appeler en fin de tour pour nettoyer le board"
        if self.firstRound:
            self.firstRound = False
            self.secondRound = True
        else:
            self.secondRound = False

Board:_Board = _Board()




    