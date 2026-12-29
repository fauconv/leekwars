# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Classe par defaut pour une strategie."""

from typing import Self

from .strategy import Strategy


########################################################################################
# DefaultStrategy
########################################################################################
class DefaultStrategy(Strategy):
    """Classe par defaut pour une strategie."""

    ##
    # isValide
    ##
    @classmethod
    def isValide(cls: type[Self])  -> bool:
        """Renvoi toujours True.

        Returns:
            Toujours True, car la stratégie par défaut est toujours utilisable.
        """
        return True

    ##
    # __init__
    ##
    def __init__(self) -> None:
        """Initiation de la strategie.

        On ne fait rien car la stratégie par défaut ne nécessite pas d'initialisation.
        """

    ##
    # firstTurn
    ##
    def firstTurn(self) -> None:  # ruff: ignore[unused-self]
        """Dit bonjour."""
        Fight.me.say("Je n'ai pas été codé pour ce mode de combat. Je ne ferai rien !")

    ##
    # otherTurn
    ##
    def otherTurn(self) -> None:
        """Ne fait rien."""
