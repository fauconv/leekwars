#############################################################################
# Script python qui initialise le moteur et choisi la strategie
#############################################################################

from leekwars.src.py.gamedebug import GD
from leekwars.src.py.engine import Strategy, Board

# BoardEffect.checkData() # test l integrite du code par rapport au nouveaute du jeu

gStrategy:Strategy = Strategy()

##
# strategies
##
from leekwars.src.py.strategies.basicstrategy.basicstrategy import BasicStrategy
if BasicStrategy.isValide():
    gStrategy = BasicStrategy()

##
# display deadEnd
##
Debug.mark([cell.cell.id for cell in Board.cells if cell.isDeadEnd],Color.BROWN,1)

##
# turn
##
def turn() -> None:
    if not Board.firstRound:
        Board.update()
    gStrategy.apply()
    Board.clean()
    GD.display()
