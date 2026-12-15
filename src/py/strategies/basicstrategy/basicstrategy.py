from leekwars.src.py.engine.strategy import Strategy
from leekwars.src.py.engine.config import *
from leekwars.src.py.engine.board import Board

#############################################################################
# BasicStrategy
#############################################################################
class BasicStrategy(Strategy):
    "implementation d'une strategie simple"

    ##
    # isValide
    ##
    @classmethod
    def isValide(cls):
        "renvoi True si la strategie peut etre utilisee"
        return True

    ##
    # __init__
    ##
    def __init__(self):
        "initiation de la strategie"

    ##
    # apply
    ##
    def apply(self):
        "execute la strategy en utilisant le moteur"

