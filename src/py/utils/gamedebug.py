
#############################################################################
# GameDebug
#############################################################################
class GameDebug:
    "Permet un debugage plus fin"
    
    __str = ""
    __opt = System.operations
    __ram = System.usedRAM

    ##
    # add 
    #
    # ajoute un element a debugger dans la liste a afficher
    ##
    @classmethod
    def add(cls, condition = True, element = None, text = "", depth = 1, limit = [], start = [], revers = [], space = ""):
        if not condition:
            return
        if text != "":
            cls.__str += text + " => "
        match element:
            case str():
                cls.__str += element
            case _ if hasattr(element, "__dict__") :
                cls.__str += str(element)
            case _ if hasattr(element, "__iter__") :
                cls.__str += str(element)
            case _:
                cls.__str += str(element)
        cls.__str += "\n"

    ##
    # addOperation
    # calcul les opt et la ram depuis le dernier addOperation et l affiche
    ##
    @classmethod
    def addOperation(cls, condition = True, text = "", short = False, previousOpt = None, previousRam = None):
        if not condition:
            return
        if previousOpt == None:
            previousOpt = cls.__opt + 34
        if previousRam == None:
            previousRam = cls.__ram
        if text != "":
            cls.__str += text + " : "
        opt2 = System.operations - previousOpt
        cls.__str += str(opt2)
        if short:
            cls.__str += "\n"
        else:
            ram2 = System.usedRAM - previousRam
            cls.__str += " ("+str(opt2*100.0/System.maxOperations)+"% Ops) / "+str(ram2)+" ("+str(ram2*100.0/System.maxRAM)+"% RAM)\n"
        cls.__ram = System.usedRAM
        cls.__opt = System.operations

    ##
    # display
    # appeler en fin de script pour afficher le debugage
    ##
    @classmethod
    def display(cls):
        cls.addOperation(text = "\n( "+str(Fight.me.tp)+" TP / "+str(Fight.me.mp)+" MP left ) total operations", previousOpt=0, previousRam=0);
        print(cls.__str)
        cls.__str = ""
        Debug.pause()
    

