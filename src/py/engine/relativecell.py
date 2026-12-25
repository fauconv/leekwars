from .tool import Tool


#############################################################################
# BoardCell
#############################################################################
class RelativeCell:
    """
    une targetCell est une cellule qui contient un poireau
    une RelativeCell est une cellule qui peut etre visé par une des armes 
    de tools et toucher la targetCell via l'AOE
    """
    id:int            # l id de la cellule vise
    AOE:float
    targetCellId:int  # l id de la cellule qui contient vraiment le poireau cible
    tools:dict[int,Tool]
    

    ##
    # __init__
    ##
    def __init__(self, cellId:int, AOE:float, targetCellId:int, tools:dict[int,Tool]) -> None:
        """
        Attention le tableau tools n'est pas copie
        """
        self.id = cellId
        self.AOE = AOE
        self.targetCellId = targetCellId
        self.tools = tools


