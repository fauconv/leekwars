from board import *

#############################################################################
# Strategy
#############################################################################
class Strategy:
    "classe par defaut pour une strategie"

    ##
    # isValide
    ##
    @classmethod
    def isValide(cls):
        "renvoi True la strategie est toujours utilisable"
        return True

    ##
    # __init__
    ##
    def __init__(self):
        "initiation de la strategie"

    ##
    # apply
    ##
    def apply(self):
        "execute la strategy en utilisant le moteur"
        Fight.me.say("Je n'ai pas été codé pour ce mode de combat alors je ne fais rien")
