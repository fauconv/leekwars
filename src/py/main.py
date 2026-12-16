#############################################################################
# Script python qui initialise le moteur et choisi la strategie
#############################################################################

from leekwars.src.py.gamedebug import *
from leekwars.src.py.engine import *

gStrategy:Strategy = Strategy()

##
# strategies
##
from leekwars.src.py.strategies.basicstrategy.basicstrategy import BasicStrategy
if BasicStrategy.isValide():
    gStrategy = BasicStrategy()

##
# turn
##
def turn():
    if not Board.firstRound:
        Board.update()
    gStrategy.apply()
    Board.clean()
    GD.display()
