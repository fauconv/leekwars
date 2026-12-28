# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Cellule relative a une target."""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .boardcell import BoardCell
    from .tool import Tool


########################################################################################
# BoardCell
########################################################################################
class RelativeCell:
    """Cellule relative a une target.

    Une targetCell est une cellule qui contient un poireau.
    une RelativeCell est une cellule qui peut etre visé par une des armes.
    de tools et toucher la targetCell via l'AOE.
    """
    cell:BoardCell        # la cellule vise
    AoE:float
    targetCell:BoardCell  # la cellule qui contient vraiment le poireau cible
    tools:dict[Tool,Tool]  # on doit mettre un dict pour s'assurer de l unicité

    ##
    # __init__
    ##
    def __init__(self, cell:BoardCell, AoE:float, targetCell:BoardCell,
                 tools:dict[Tool, Tool]) -> None:
        """Attention le tableau tools n'est pas copie."""
        self.cell = cell
        self.AoE = AoE
        self.targetCell = targetCell
        self.tools = tools
