
#############################################################################
# Board
# plateau du jeu / Encapsulation de Field et Fight
# singleton Board
#############################################################################
from typing import Any, Final
from .boardcell import *

class _Board:

    firstRound:bool
    secondRound:bool
    maxAOERange:int
    me:Any # (BoardMe) TODO: voir si on peut importer BoardLeek pour typer comme il faut
    myPlayOrder:int
    currentRound:Any #(RealRound)
    previousRounds:list[Any] # (list[RealRound])
    centerCell:BoardCell
    enemies:list[Any]   # (list[Ennemy])
    allies:list[Any]    # (list[Allie])
    leeks:dict[int,Any] # (dict[int,BoardLeek])
    cells:dict[int,dict[int,BoardCell]]
    
    MAX_DISTANCE:Final[int]   = 35 # 2*17+1
    MAX_COORD:Final[int]      = 18
    MIN_COORD:Final[int]      = -17

    ##
    # __init__
    ##
    def __init__(self) -> None:
        
        self.firstRound = True
        self.secondRound = False
        self.maxAOERange = 0
        self.cells = {}
        
        # cells creations
        interCellNull:InterCellInfo = InterCellInfo() ## il faut creer tous les tools avant de cree les intercell
        for x in range(_Board.MIN_COORD,_Board.MAX_COORD):
            self.cells[x] = {}
            for y in range(_Board.MIN_COORD+abs(x),_Board.MAX_COORD-abs(x)):
                self.cells[x][y] = BoardCell(x, y, interCellNull)
        
        self.centerCell = self.cells[0][0]

        # voisin creations
        for x in self.cells:
            for y in self.cells[x]:
                for direction, xy in BoardCell.XY_DIRECTION.items():
                    vx = x + xy[0]
                    vy = y + xy[1]
                    if vx in self.cells and vy in self.cells[vx]:
                        setattr(self.cells[x][y], direction, self.cells[vx][vy])
                    else:
                        setattr(self.cells[x][y], direction, None)
                        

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

Board = _Board()





    