# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Racine de l'importation en diamant."""

from abc import ABC

from leekwars.src.py.engine import (
  BoardEnemy,
  RoundEnemy,
  RoundMe,
  Strategy,
)


########################################################################################
# Root
########################################################################################
class Root(Strategy, ABC):
    """Racine de l'importation en diamant."""

    boardEnemy:BoardEnemy
    roundMe:RoundMe
    roundEnemy:RoundEnemy
