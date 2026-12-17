
#############################################################################
# GameDebug version NO DEBUG !!!!!!!!
#############################################################################
from typing import Any

class GameDebug:
    """Simule le vrai gameDebug"""
    
    ##
    # add 
    ##
    @classmethod
    def add(cls, element:Any = None, text:str = "", condition:bool = True, depth:int = 1, limit:list[int] = [], start:list[int] = [], revers:list[bool] = [], space:str = "") -> None:
        """Ajoute un element a debugger dans les logs"""

    ##
    # addOperation
    ##
    @classmethod
    def addOperation(cls, text:str = "", short:bool = True, condition:bool = True, previousOpt:int|None = None, previousRam:int|None = None) -> None:
        """Calcul les opt et la ram depuis le dernier addOperation et les mets dans les logs"""

    ##
    # display
    # appeler en fin de script pour afficher le debugage
    ##
    @classmethod
    def display(cls) -> None:
        """A utiliser en fin de script pour afficher les logs"""
        Debug.pause()
    
