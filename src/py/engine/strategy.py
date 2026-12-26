# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Classe exemple pour créer une nouvelle strategie de combat."""

from typing import Self


########################################################################################
# Strategy
########################################################################################
class Strategy:
    """Classe par defaut pour une strategie."""

    ##
    # isValide
    ##
    @classmethod
    def isValide(cls: type[Self])  -> bool:
        """Renvoi True si la stratégie est utilisable pour ce combat.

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
    # apply
    ##
    def apply(self) -> None:  # ruff: ignore[PLR6301]
        """Execute la strategy en utilisant le moteur."""
        Fight.me.say("Je n'ai pas été codé pour ce mode de combat. Je ne ferai rien !")
