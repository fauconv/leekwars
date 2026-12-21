#############################################################################
# Strategy
#############################################################################
from typing import TYPE_CHECKING, Any
if TYPE_CHECKING:
    System: Any
    Fight: Any
    Debug: Any

class Strategy:
    """classe par defaut pour une strategie"""

    ##
    # isValide
    ##
    @classmethod
    def isValide(cls)  -> bool:
        """renvoi True la strategie est toujours utilisable"""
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
        Fight.me.say("Je n'ai pas été codé pour ce mode de combat alors je ne fais rien")
