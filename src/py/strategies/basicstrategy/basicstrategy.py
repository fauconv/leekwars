#############################################################################
# BasicStrategy
#############################################################################
from leekwars.src.py.engine.strategy import Strategy
from typing import Self

class BasicStrategy(Strategy):
    """implementation d'une strategie simple"""

    ##
    # isValide
    ##
    @classmethod
    def isValide(cls: type[Self]) -> bool:
        """renvoi True si la strategie peut etre utilisee"""
        return True

    ##
    # __init__
    ##
    def __init__(self) -> None:
        """initiation de la strategie"""
        

    ##
    # apply
    ##
    def apply(self) -> None:
        """execute la strategy en utilisant le moteur"""

