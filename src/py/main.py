#############################################################################
# Script python qui initialise le moteur et choisi la strategie
#############################################################################

from leekwars.src.py.gamedebug import *
from leekwars.src.py.engine.strategy import Strategy
from leekwars.src.py.engine.board import Board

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
for cell in Board.cells:
    if cell.isDeadEnd:
        Debug.mark(cell.cell,Color.BROWN,1) #Color.BROWN est valide c est l editeur qui se plante

##
# turn
##
def turn():
    if not Board.firstRound:
        Board.update()
    gStrategy.apply()
    Board.clean()
    GD.display()
