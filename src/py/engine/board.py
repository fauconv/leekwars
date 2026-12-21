
#############################################################################
# Board
# singleton Board
#############################################################################
from typing import TYPE_CHECKING, Any, Final
from .boardcell import BoardCell
from .boardleek import BoardMe, BoardLeek, BoardEnemy, BoardAllie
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
    Item: Any
    Weapon: Any
    Chip: Any
    Entity: Any
    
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
    myId:int
    myTurnOrder:int
    leeks:dict[int,BoardLeek]
    enemies:list[BoardEnemy]
    allies:list[BoardAllie]

    """
    currentRound:Any #(RealRound)
    previousRounds:list[Any] # (list[RealRound])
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
        # attention me.id = 0 != me.entity.id
        self.me    = BoardMe()
        self.myId  = self.me.id
        self.myTurnOrder = self.me.turnOrder
        self.leeks = {self.myId:self.me}
        self.maxAOERange = self.me.maxAOERange

        # creation des Ennemies
        # attention BoardEnemy.id = 0 != BoardEnemy.entity.id
        ens:list[Entity] = Fight.getAliveEnemies()
        self.enemies = []
        for en in ens:
            leek:BoardEnemy = BoardEnemy(en,self.myTurnOrder)
            self.leeks[leek.id] = leek
            self.enemies.append(leek)
            if leek.maxAOERange > self.maxAOERange:
                self.maxAOERange = leek.maxAOERange
        
        # creation des Allies
        # attention BoardAllie.id = 0 != BoardAllie.entity.id
        ens = Fight.getAliveAllies()
        self.allies = []
        for en in ens:
            allie:BoardAllie = BoardAllie(en,self.myTurnOrder)
            self.leeks[allie.id] = allie
            self.allies.append(allie)

        # creation des cells
        # attention BoardCell.id != BoardCell.cell.id
        compteur:int = 0
        for x in range(self.MIN_COORD,self.MAX_COORD):
            self.cellFromXY[x] = {}
            for y in range(self.MIN_COORD+abs(x),self.MAX_COORD-abs(x)): #faire 2 fois abs(x) coute moins cher
                self.cells.append(BoardCell(x, y, compteur))
                self.cellFromXY[x][y] = self.cells[compteur]
                compteur+=1

         # calcul des voisins et des interCell
        for cellFrom in self.cells:
            cellFrom.init2(self.cellFromXY,self.cells,_Board.NB_CELLS,self.maxAOERange)           

        self.centerCell = self.cellFromXY[0][0]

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




    