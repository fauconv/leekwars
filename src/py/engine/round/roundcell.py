#############################################################################
# RoundCell
#############################################################################
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..boardcell import BoardCell
    from .roundleek import RoundLeek
    from .round import Round

class RoundCell:
    
    cell:"BoardCell"
    leekOnCell:"RoundLeek"|None

    roundObj:"Round"

    ##
    # __init__
    ##
    def __init__(self, roundObj:"Round", cell:"BoardCell"):
        self.cell = cell
        self.roundObj = roundObj
        self.leekOnCell = None



