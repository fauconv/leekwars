#############################################################################
# Script python qui initialise le moteur et choisi la strategie
#############################################################################

from leekwars.src.py.gamedebug import *
from leekwars.src.py.engine import *

##
# strategies
##
from leekwars.src.py.strategies.basicstrategy.basicstrategy import BasicStrategy

##
# initialisation
##
gStrategy = None
if BasicStrategy.isValide():
    gStrategy = BasicStrategy()
else:
    gStrategy = Strategy()

##
# turn
##
def turn():
    if not Board.firstRound:
        Board.update()
    gStrategy.apply()
    Board.clean()
    GD.display()
