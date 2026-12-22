
# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV
#############################################################################
# gamenodebug creer tous les elements necessaire a l utilisation de GD mais sans effectuer les operations.
# Cette classe s'active a la racine du module
#############################################################################
from typing import Any, Self

class GameDebug:
    """Permet de ne pas executer les debugage qui ont ete demandé avec la commande GD."""
    
    ##
    # __new__
    ##
    def __new__(cls: type[Self], *args: Any, **kwargs: Any) -> Self:
        """La classe ne peut pas etre instancie."""
        raise TypeError(f"{cls.__name__} can not be instanciated.")

    ##
    # add 
    ##
    @classmethod
    def add(cls: type[Self], element:Any = None, text:str = "", condition:bool = True, depth:int = 1, 
            limit:list[int] = [], start:list[int] = [], revers:list[bool] = [], space:str = "") -> None:
        """Ne fait rien."""

    ##
    # displayMethods
    ##
    @classmethod
    def displayMethods(cls: type[Self], element:Any = None, text:str = "", condition:bool = True) -> None:
        """Ne fait rien."""
        
    ##
    # addOperation
    ##
    @classmethod
    def addOperation(cls: type[Self], text:str = "", short:bool = True, condition:bool = True, previousOpt:int|None = None, previousRam:int|None = None) -> None:
        """Ne fait rien."""

    ##
    # display
    # appeler en fin de script pour afficher le debugage
    ##
    @classmethod
    def display(cls: type[Self]) -> None:
        """Ce contente de faire une pause."""
        Debug.pause()
