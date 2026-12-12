#############################################################################
# GameDebug
# permet un debugage plus fin 
#############################################################################
class GameDebug:
    __str = ""
    __opt = System.operations
    __ram = System.usedRAM

    ##
    # addOperation
    # calcul les opt et la ram depuis le dernier addOperation et l affiche
    ##
    @classmethod
    def addOperation(cls, condition = True, text = "", previousOpt = None, previousRam = None):
        if condition == False:
            return
        if previousOpt == None:
            previousOpt = cls.__opt + 34
        if previousRam == None:
            previousRam = cls.__ram
        opt2 = System.operations - previousOpt
        ram2 = System.usedRAM - previousRam
        cls.__str += text+" : "+str(opt2)+" ("+str(opt2*100.0/System.maxOperations)+"% Ops) / "+str(ram2)+" ("+str(ram2*100.0/System.maxRAM)+"% RAM)\n"
        cls.__ram = System.usedRAM
        cls.__opt = System.operations

    ##
    # display
    # appeler en fin de script pour afficher le debugage
    ##
    @classmethod
    def display(cls):
        cls.addOperation(text = "( "+str(Fight.me.tp)+" TP / "+str(Fight.me.mp)+" MP left ) total operations", previousOpt=0, previousRam=0);
        print(cls.__str)
        cls.__str = ""
        Debug.pause()