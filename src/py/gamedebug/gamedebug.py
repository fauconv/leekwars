
#############################################################################
# GameDebug
#############################################################################
class GameDebug:
    "Permet un debugage plus fin en generant des logs detailles en fin de script"
    
    __str = ""
    __opt = 0
    __ram = 0

    ##
    # dicoParcour
    ##
    @classmethod
    def __iterParcour(cls, element, depth, limit, start, revers, space):
        cls.__str += " ["
        if len(element) > 0:
            cls.__str +="\n"
            space2 = space + " "
            depth -= 1
            # c est mieux "for key in range(len(element))"
            # plutot que "for key, value in enumerate(element)" 
            for key in range(len(element)): 
                cls.__str += space2+str(key)+": "
                cls.add(True, element[key], "", depth, limit, start, revers, space)
            cls.__str += space
        cls.__str +="]"

    ##
    # dicoParcour
    ##
    @classmethod
    def __dicoParcour(cls, element, depth, limit, start, revers, space):
        cls.__str += " {"
        if len(element) > 0:
            cls.__str +="\n"
            space2 = space + " "
            depth -= 1
            for key in element:
                cls.__str += space2+str(key)+": "
                cls.add(True, element[key], "", depth, limit, start, revers, space)
            cls.__str += space
        cls.__str +="}"

    ##
    # dictDebug
    ##
    @classmethod
    def __dictDebug(cls, element, depth, limit, start, revers, space):
        cls.__str += element.__class__.__name__
        if depth == 0:
            return
        cls.__dicoParcour(element.__dict__, depth, limit, start, revers, space)

    ##
    # slotsDebug
    ##
    @classmethod
    def __slotsDebug(cls, element, depth, limit, start, revers, space):
        cls.__str += element.__class__.__name__
        if depth == 0:
            return
        cls.__dicoParcour(element.__slots__, depth, limit, start, revers, space)    
        
    ##
    # iterDebug
    ##
    @classmethod
    def __iterDebug(cls, element, depth, limit, start, revers, space):
        cls.__str += element.__class__.__name__
        if depth == 0:
            return
        if isinstance(element, dict):
            cls.__dicoParcour(element, depth, limit, start, revers, space)
            return    
        cls.__iterParcour(element, depth, limit, start, revers, space)

    ##
    # add 
    #
    ##
    @classmethod
    def add(cls, condition = True, element = None, text = "", depth = 1, limit = [], start = [], revers = [], space = ""):
        "Ajoute un element a debugger dans les logs"

        if not condition:
            return
        if text != "":
            cls.__str += text + " => "
        match element:
            case str():
                cls.__str += element
            case _ if hasattr(element, "__slots__") :
                cls.__slotsDebug(element, depth, limit, start, revers, space)
            case _ if hasattr(element, "__dict__") :
                cls.__dictDebug(element, depth, limit, start, revers, space)
            case _ if hasattr(element, "__iter__") :
                cls.__iterDebug(element, depth, limit, start, revers, space)
            case _:
                cls.__str += str(element)
        cls.__str += "\n"

    ##
    # addOperation
    ##
    @classmethod
    def addOperation(cls, condition = True, text = "", short = True, previousOpt = None, previousRam = None):
        "Calcul les opt et la ram depuis le dernier addOperation et les mets dans les logs"

        if not condition:
            return
        if text != "":
            if previousOpt == None:
                previousOpt = cls.__opt + 45
            cls.__str += text + " : "
            opt2 = System.operations - previousOpt
            cls.__str += str(opt2)
            if short:
                cls.__str += "\n"
            else:
                if previousRam == None:
                    previousRam = cls.__ram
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
        "A utiliser en fin de script pour afficher les logs"

        cls.addOperation(text = "\n( "+str(Fight.me.tp)+" TP / "+str(Fight.me.mp)+" MP left ) total operations", previousOpt=0, previousRam=0, short=False);
        print(cls.__str)
        cls.__str = ""
        Debug.pause()
    

