#############################################################################
# Board
# plateau du jeu / Encapsulation de Field et Fight
# singleton
#############################################################################
class _Board:

    """
        bool firstRound
        bool secondRound
        maxAOERange
        me
        myPlayOrder
        maxAOERange
        currentRound
        previousRounds = []
        centerCell
        enemies = []
        allies  = []
        leeks
        cells = [] 
    """
    MAX_DISTANCE = 34 # 2*17

    ##
    # __init__
    ##
    def __init__(self):
        self.firstRound = True
        self.secondRound = False
        self.maxAOERange = 0

    ##
    # update()
    ##
    def update(self):
        "a appeler a chaque tour sauf au premier tour"
    
    ##
    # clean()
    ##
    def clean(self):
        "a appeler en fin de tour pour nettoyer le board"
        if self.firstRound:
            self.firstRound = False
            self.secondRound = True
        else:
            self.secondRound = False

Board = _Board()





    