# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Classe exemple pour créer une nouvelle strategie de combat."""

from abc import ABC, abstractmethod
from typing import Self


########################################################################################
# Strategy
########################################################################################
class Strategy(ABC):
    """La classe doit implementer 4 méthodes."""

    ##
    # isValide
    ##
    @classmethod
    @abstractmethod
    def isValide(cls: type[Self])  -> bool:
        """Renvoi True si la stratégie est utilisable pour ce combat.

        Returns:
            True si la stratégie est utilisable pour ce combat.
        """

    ##
    # __init__
    ##
    @abstractmethod
    def __init__(self) -> None:
        """Initiation de la strategie.

        Executé seulement au premier tour avant de début du tour, mais
        après l'initialisation du board.
        """

    ##
    # firstTurn
    ##
    @abstractmethod
    def firstTurn(self) -> None:
        """Execute la strategy du premier tour."""

    ##
    # otherTurn
    ##
    @abstractmethod
    def otherTurn(self) -> None:
        """Execute la strategy des tours suivant en utilisant le moteur."""
