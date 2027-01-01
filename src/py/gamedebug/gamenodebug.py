# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Mode 'inactif' de gamedebug."""

from typing import Self


########################################################################################
# GameNoDebug
########################################################################################
class GameNoDebug:
    """GameNoDebug, version NO debug.

    Permet de ne pas executer les debugages qui ont ete demandés avec la commande GD.
    """

    ##
    # __new__
    ##
    def __new__(cls:type[Self], *_args:object, **_kwargs:object) -> Self:
        """Bloque l'instantiation.

        La classe ne peut pas etre instancie. Toutes les methodes sont des methodes de
        classe.

        Raises:
            TypeError: A chaque tentative d'instanciation de la classe.
        """
        msg:str = f"{cls.__name__} can not be instanciated."  # pour ruff
        raise TypeError(msg)

    ##
    # add
    ##
    @classmethod
    def add(cls: type[Self],
        element:object = None,
        text:str = "",
        *,  # <-- Tout ce qui suit est obligatoire en argument nommé
        condition:bool = True,
        depth:int = 1,
        limit:list[int] = [],    # ruff: ignore[mutable-parameter-default]
        start:list[int] = [],    # ruff: ignore[mutable-parameter-default]
        revers:list[bool] = [],  # ruff: ignore[mutable-parameter-default]
        _space:str = ""
    ) -> None:
        """Ne fait rien."""

    ##
    # displayMethods
    ##
    @classmethod
    def displayMethods(cls: type[Self],
        element:object = None,
        text:str = "",
        *,
        condition:bool = True
    ) -> None:
        """Ne fait rien."""

    ##
    # addOperation
    ##
    @classmethod
    def addOperation(cls: type[Self],
        text:str = "",
        *,
        short:bool = True,
        condition:bool = True,
        totalCount:bool = False
    ) -> None:
        """Ne fait rien."""

    ##
    # display
    ##
    @classmethod
    def display(cls: type[Self]) -> None:
        """Ce contente de faire une pause."""
        Debug.pause()
