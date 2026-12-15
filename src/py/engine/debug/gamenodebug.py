
#############################################################################
# GameDebug version NO DEBUG !!!!!!!!
#############################################################################
class GameDebug:
    "Simule le vrai gameDebug"
    
    ##
    # add 
    #
    ##
    @classmethod
    def add(cls, condition = True, element = None, text = "", depth = 1, limit = [], start = [], revers = [], space = ""):
        "Simule la fonction add"

    ##
    # addOperation
    ##
    @classmethod
    def addOperation(cls, condition = True, text = "", short = False, previousOpt = None, previousRam = None):
        "Simule la fonction addOperation"

    ##
    # display
    # appeler en fin de script pour afficher le debugage
    ##
    @classmethod
    def display(cls):
        "Simule la fonction display et ne fait que la pause"
        Debug.pause()
    

