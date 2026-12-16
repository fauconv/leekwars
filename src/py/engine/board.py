
#############################################################################
# Board
# plateau du jeu / Encapsulation de Field et Fight
# singleton
#############################################################################
from typing import Any
class _Board:

    firstRound:bool
    secondRound:bool
    maxAOERange:int
    me:Any # (BoardMe) TODO: voir si on peut importer BoardLeek pour typer comme il faut
    myPlayOrder:int
    currentRound:Any #(RealRound)
    previousRounds:list[Any] # (list[RealRound])
    centerCell:Any      # (BoardCell)
    enemies:list[Any]   # (list[Ennemy])
    allies:list[Any]    # (list[Allie])
    leeks:dict[int,Any] # dict[int,BoardLeek]
    cells:list[Any]     #list[BoardCell]
    
    MAX_DISTANCE = 34 # 2*17
    NB_CELLS     = 613

    ##
    # __init__
    ##
    def __init__(self) -> None:
        self.firstRound = True
        self.secondRound = False
        self.maxAOERange = 0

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





    