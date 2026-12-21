#############################################################################
# GameDebug
#############################################################################
from typing import TYPE_CHECKING, Any, Self
from enum import Enum
if TYPE_CHECKING:
    System: Any
    Fight: Any
    Debug: Any


class GameDebug:
    """Permet un debugage plus fin en generant des logs detailles en fin de script plutot que d'utiliser print ou Debug.

    Grace au methodes add et addOperation ajoutez les logs que vous desirez. Puis en fin de script (ou ailleurs) faites un appel a la methode display().

    Exemple : 
        from gamedebug import GD
        GD.add(MaVariable)
        GD.display()
    """
    
    __str:str = ""
    __opt:int = 0
    __ram:int = 0

    ##
    # __new__
    ##
    def __new__(cls: type[Self], *args: Any, **kwargs: Any) -> Self:
        """La classe ne peut pas etre instancie. Toutes les methodes sont des methodes de classe."""
        raise TypeError(f"{cls.__name__} can not be instanciated.")

    ##
    # __iterParcour
    ##
    @classmethod
    def __iterParcour(cls: type[Self], element:Any, depth:int, limit:list[int], start:list[int], revers:list[bool], space:str) -> None:
        cls.__str += " ["
        if len(element) > 0:
            cls.__str +="\n"
            depth -= 1
            space2:str = space + " " 
            for key, value in enumerate(element): 
                cls.__str += f"{space2}{key}: "
                cls.add(value, "", True, depth, limit, start, revers, space2)
            cls.__str += space
        cls.__str +="]"

    ##
    # __dicoParcour
    ##
    @classmethod
    def __dicoParcour(cls: type[Self], element:Any, depth:int, limit:list[int], start:list[int], revers:list[bool], space:str) -> None:
        cls.__str += " {"
        if len(element) > 0:
            cls.__str +="\n"
            depth -= 1
            space2:str = space + " "
            for key, value in element.items():
                cls.__str += f"{space2}{key}: "
                cls.add(value, "", True, depth, limit, start, revers, space2)
            cls.__str += space
        cls.__str +="}"

    ##
    # __objectParcour
    ##
    @classmethod
    def __objectParcour(cls: type[Self], element:Any, depth:int, limit:list[int], start:list[int], revers:list[bool], space:str) -> None:
        cls.__str += " {"
        listProp:list[str] = [attr for attr in dir(element) if not attr.startswith('__') and not callable(getattr(element,attr))]
        if len(listProp) > 0:
            cls.__str +="\n"
            depth -= 1
            space2:str = space + " "
            for key in listProp:
                cls.__str += f"{space2}{key}: "
                cls.add(getattr(element,key), "", True, depth, limit, start, revers, space2)
            cls.__str += space
        cls.__str +="}"

    ##
    # add 
    ##
    @classmethod
    def add(cls: type[Self], element:Any = None, text:str = "", condition:bool = True, depth:int = 1, limit:list[int] = [], start:list[int] = [], revers:list[bool] = [], __space:str = "") -> None:
        """Ajoute un element a detailler dans les logs.
        
            Parameters:
                element   : l objet a afficher
                text      : un texte assosier a l element
                condition : le log ne s affiche pas si la condition est fausse
                depth     : profondeur de detail souhaite. (default: 1 = pas de sous niveau)
                limit     : TODO
                start     : TODO
                revers    : TODO
        """

        if not condition:
            return
        if text != "":
            cls.__str += text + " => "
        match element:
            case str():
                cls.__str += element
            case _ if hasattr(element, "__slots__") :
                cls.__str += element.__class__.__name__
                if depth > 0:
                    cls.__dicoParcour(element.__slots__, depth, limit, start, revers, __space)
            case _ if hasattr(element, "__dict__") :
                cls.__str += element.__class__.__name__
                if depth > 0:
                    if isinstance(element, Enum):
                        cls.__dicoParcour(element.__dict__, depth, limit, start, revers, __space) # type = Enum
                    else:
                        cls.__objectParcour(element, depth, limit, start, revers, __space) # type = Object
            case _ if hasattr(element, "__iter__") :
                cls.__str += element.__class__.__name__
                if depth > 0:
                    if hasattr(element, "items") and callable(getattr(element, "items")):
                        cls.__dicoParcour(element, depth, limit, start, revers, __space) # type = dict
                    else:
                        cls.__iterParcour(element, depth, limit, start, revers, __space) # type = list   
            case _:
                cls.__str += str(element)
        cls.__str += "\n"

    ##
    # displayMethods
    ##
    @classmethod
    def displayMethods(cls: type[Self], element:Any = None, text:str = "", condition:bool = True) -> None:
        """Affiche la liste des fonctions appelables de l'objet ou de la classe
        
            Parameters:
                element   : l objet ou la classe a analyser
                text      : un texte assosier a l element
                condition : le log ne s affiche pas si la condition est fausse
        """
        if not condition:
            return
        if text != "":
            cls.__str += text + " => "
        cls.__str += element.__class__.__name__
        cls.__str += " {"
        listProp:list[str] = [attr for attr in dir(element) if not attr.startswith('__') and callable(getattr(element,attr))]
        if len(listProp) > 0:
            cls.__str +="\n"
            for key in listProp:
                cls.__str += f"  {key}\n"
        cls.__str +="}\n"

    ##
    # addOperation
    ##
    @classmethod
    def addOperation(cls: type[Self], text:str = "", short:bool = True, condition:bool = True, totalCount:bool = False) -> None:
        """Calcul et affiche le nombre d operation et la ram consomme depuis l appel precedant de addOperation. Tous les parametres sont optionnels
        
            Parameters:
                text      : un texte assosier au compte
                short     : si faux affiche la operation ET la ram consommee en pourcentage. Par defaut seul le nombre d'operations est afffiche
                condition : le log ne s affiche pas si la condition est fausse
                totalCount: si vrai, affiche le nombre d operation depuis le debut du script
            
            exemple:
                GD.addOperation() #je reinitialise le compteur
                # je ne fais rien
                GD.addOperation("Combien vaut mon compteur ?") # il vaut toujours 0 je n ai rien fait
                a = 3 # je fais un truc
                GD.addOperation("et la ?") # ici il correspond au coup de l affectation de a
                GD.display() # je n oublie pas d afficher les logs a la fin sinon je ne vois rien. Cela ajoute une pause et affiche aussi le nombre total d'operations consommées depuis le debut du script.

        """

        if not condition:
            return
        if text != "":
            previousOpt = 0
            if not totalCount:
                previousOpt = cls.__opt + 35 #nombre d operation consomme par addOperation lui meme
            cls.__str += text + " : "
            opt2 = System.operations - previousOpt
            cls.__str += str(opt2)
            if short:
                cls.__str += "\n"
            else:
                previousRam = 0
                if not totalCount:
                    previousRam = cls.__ram
                ram2 = System.usedRAM - previousRam
                cls.__str += f" ({opt2/System.maxOperations:%} Ops) / {ram2} ({ram2/System.maxRAM:%} RAM)\n"
        cls.__ram = System.usedRAM
        cls.__opt = System.operations

    ##
    # display
    ##
    @classmethod
    def display(cls: type[Self]) -> None:
        """A utiliser sans parametre pour afficher l ensemble des logs a la position choisi ainsi que le nombre d operations consommees au total a ce point. display() peut etre utilise plusieurs fois. Il genere une pause a chaque appel."""

        cls.addOperation(f"( {Fight.me.tp} TP / {Fight.me.mp} MP left ) total operations", False, True, True);
        print(cls.__str)
        cls.__str = ""
        Debug.pause()
    

