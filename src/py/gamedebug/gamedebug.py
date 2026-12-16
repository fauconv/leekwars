#############################################################################
# GameDebug
#############################################################################
from typing import Any

class GameDebug:
    "Permet un debugage plus fin en generant des logs detailles en fin de script"
    
    __str:str = ""
    __opt:int = 0
    __ram:int = 0

    ##
    # __iterParcour
    ##
    @classmethod
    def __iterParcour(cls, element:Any, depth:int, limit:list[int], start:list[int], revers:list[bool], space:str) -> None:
        cls.__str += " ["
        if len(element) > 0:
            cls.__str +="\n"
            space2:str = space + " "
            depth -= 1
            # c est mieux "for key in range(len(element))"
            # plutot que "for key, value in enumerate(element)" 
            for key in range(len(element)): 
                cls.__str += f"{space2}{key}: "
                cls.add(True, element[key], "", depth, limit, start, revers, space)
            cls.__str += space
        cls.__str +="]"

    ##
    # __dicoParcour
    ##
    @classmethod
    def __dicoParcour(cls, element:Any, depth:int, limit:list[int], start:list[int], revers:list[bool], space:str) -> None:
        cls.__str += " {"
        if len(element) > 0:
            cls.__str +="\n"
            space2:str = space + " "
            depth -= 1
            for key in element:
                cls.__str += f"{space2}{key}: "
                cls.add(True, element[key], "", depth, limit, start, revers, space)
            cls.__str += space
        cls.__str +="}"

    ##
    # __dictDebug
    ##
    @classmethod
    def __dictDebug(cls, element:Any, depth:int, limit:list[int], start:list[int], revers:list[bool], space:str) -> None:
        cls.__str += element.__class__.__name__
        if depth == 0:
            return
        cls.__dicoParcour(element.__dict__, depth, limit, start, revers, space)

    ##
    # __slotsDebug
    ##
    @classmethod
    def __slotsDebug(cls, element:Any, depth:int, limit:list[int], start:list[int], revers:list[bool], space:str) -> None:
        cls.__str += element.__class__.__name__
        if depth == 0:
            return
        cls.__dicoParcour(element.__slots__, depth, limit, start, revers, space)    
        
    ##
    # __iterDebug
    ##
    @classmethod
    def __iterDebug(cls,  element:Any, depth:int, limit:list[int], start:list[int], revers:list[bool], space:str) -> None:
        cls.__str += element.__class__.__name__
        if depth == 0:
            return
        if isinstance(element, dict):
            cls.__dicoParcour(element, depth, limit, start, revers, space)
            return    
        cls.__iterParcour(element, depth, limit, start, revers, space)

    ##
    # add 
    ##
    @classmethod
    def add(cls, condition:bool = True, element:Any = None, text:str = "", depth:int = 1, limit:list[int] = [], start:list[int] = [], revers:list[bool] = [], space:str = "") -> None:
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
    def addOperation(cls, condition:bool = True, text:str = "", short:bool = True, previousOpt:int|None = None, previousRam:int|None = None) -> None:
        "Calcul les opt et la ram depuis le dernier addOperation et les mets dans les logs"

        if not condition:
            return
        if text != "":
            if previousOpt == None:
                previousOpt = cls.__opt + 35
            cls.__str += text + " : "
            opt2 = System.operations - previousOpt
            cls.__str += str(opt2)
            if short:
                cls.__str += "\n"
            else:
                if previousRam == None:
                    previousRam = cls.__ram
                ram2 = System.usedRAM - previousRam
                cls.__str += f" ({opt2/System.maxOperations:%}% Ops) / {ram2} ({ram2/System.maxRAM:%}% RAM)\n"
        cls.__ram = System.usedRAM
        cls.__opt = System.operations

    ##
    # display
    # appeler en fin de script pour afficher le debugage
    ##
    @classmethod
    def display(cls) -> None:
        "A utiliser en fin de script pour afficher les logs"

        cls.addOperation(text = f"\n( {Fight.me.tp} TP / {Fight.me.mp} MP left ) total operations", previousOpt=0, previousRam=0, short=False);
        print(cls.__str)
        cls.__str = ""
        Debug.pause()
    

