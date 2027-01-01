# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Mode 'actif' de gamedebug."""

from collections.abc import Collection, Mapping
from enum import Enum
from typing import Self


########################################################################################
# GameDebug
########################################################################################
class GameDebug:
    """GameDebug, version debug.

    Permet un debugage plus fin en generant des logs detailles en fin de
    script plutot que d'utiliser print ou Debug.
    Grace au methodes add et addOperation ajoutez les logs que vous desirez.
    Puis en fin de script (ou ailleurs) faites un appel a la methode display().

    Exemple :
        from gamedebug import GD
        ...
        GD.add(MaVariable)
        ...
        GD.display()
    """

    __str:str = ""
    __opt:int = 0
    __ram:int = 0

    ##
    # __new__
    ##
    def __new__(cls:type[Self], *_args:object, **_kwargs:object) -> Self:
        """Bloque l'instantiation.

        La classe ne peut pas etre instancie. Toutes les methodes sont des
        methodes de classe.

        Raises:
            TypeError: A chaque tentative d'instanciation de la classe.
        """
        msg:str = f"{cls.__name__} can not be instanciated."  # pour ruff
        raise TypeError(msg)

    ##
    # __iterParcour
    ##
    @classmethod
    def __iterParcour(cls:type[Self], element:Collection[object], depth:int,
                      limit:list[int], start:list[int], revers:list[bool],
                      space:str) -> None:
        cls.__str += " ["
        if len(element) > 0:
            cls.__str += "\n"
            depth -= 1
            space2:str = space + " "
            for key, value in enumerate(element):
                cls.__str += f"{space2}{key}: "
                cls.add(value, "", condition=True, depth=depth,
                limit=limit, start=start, revers=revers, _space=space2)
            cls.__str += space
        cls.__str += "]"

    ##
    # __dicoParcour
    ##
    @classmethod
    def __dicoParcour(cls: type[Self], element:Mapping[object, object], depth:int,
                      limit:list[int], start:list[int], revers:list[bool],
                      space:str) -> None:
        cls.__str += " {"
        if len(element) > 0:
            cls.__str += "\n"
            depth -= 1
            space2:str = space + " "
            for key, value in element.items():
                if not str(key).startswith("_"):
                    cls.__str += f"{space2}{key}: "
                    cls.add(value, "", condition=True, depth=depth,
                    limit=limit, start=start, revers=revers, _space=space2)
            cls.__str += space
        cls.__str += "}"

    ##
    # add
    ##
    @classmethod
    def add(cls: type[Self],
        element:object = None,
        text:str = "",
        *,  # <-- Tout ce qui suit est obligatoire en argument nommé
        condition:bool = True,
        depth:int = 1,
        limit:list[int] = [],    # ruff: ignore[mutable-parameter-default]
        start:list[int] = [],    # ruff: ignore[mutable-parameter-default]
        revers:list[bool] = [],  # ruff: ignore[mutable-parameter-default]
        _space:str = ""
    ) -> None:
        """Ajoute un element a detailler dans les logs.

        Args:
            element   : l objet a afficher
            text      : un texte assosier a l element
            condition : le log ne s affiche pas si la condition est fausse
            depth     : profondeur de detail souhaite. (default: 1 = pas de sous niveau)
            limit     : TODO:
            start     : TODO:
            revers    : TODO:
        """
        if not condition:
            return
        name:str = element.__class__.__name__  # corrige une erreur pyright
        if text:
            cls.__str += text + " => "
        match element:
            case str():
                cls.__str += element
            case Enum():
                cls.__str += str(element)
            case _ if hasattr(element, "__dict__"):
                cls.__str += name
                if depth > 0:
                    cls.__dicoParcour(getattr(element, "__dict__"),  # ruff: ignore[getattr-with-constant]
                        depth, limit, start, revers, _space)
            case Mapping():
                cls.__str += name
                if depth > 0:
                    cls.__dicoParcour(element, depth, limit, start, revers, _space)  # pyright: ignore[reportUnknownArgumentType]
            case Collection():
                cls.__str += name
                if depth > 0:
                    cls.__iterParcour(element, depth, limit, start, revers, _space)  # pyright: ignore[reportUnknownArgumentType]
            case _:
                cls.__str += str(element)
        cls.__str += "\n"

    ##
    # displayMethods
    ##
    @classmethod
    def displayMethods(cls: type[Self],
        element:object = None,
        text:str = "",
        *,
        condition:bool = True
    ) -> None:
        """Affiche la liste des fonctions appelables de l'objet ou de la classe.

        Args:
            element   : l objet ou la classe a analyser
            text      : un texte assosier a l element
            condition : le log ne s affiche pas si la condition est fausse
        """
        if not condition:
            return
        if text:
            cls.__str += text + " => "
        cls.__str += element.__class__.__name__
        cls.__str += " {"
        listProp:list[str] = [attr for attr in dir(element)
            if not attr.startswith("__") and callable(getattr(element,attr))]
        if len(listProp) > 0:
            cls.__str += "\n"
            for key in listProp:
                cls.__str += f"  {key}\n"
        cls.__str += "}\n"

    ##
    # addOperation
    ##
    @classmethod
    def addOperation(cls: type[Self],
        text:str = "",
        *,
        short:bool = True,
        condition:bool = True,
        totalCount:bool = False
    ) -> None:
        """Calcul et affiche le nombre d operation et la ram consomme.

        Depuis l appel precedant de addOperation ou depuis le début.
        Par defaut seul le nombre d'operations est afffiche

        Args:
            text      : un texte assosier au compte
            short     : si faux affiche la operation ET la ram consommee en pourcentage.
            condition : le log ne s affiche pas si la condition est fausse
            totalCount: si vrai, affiche le nombre d operation depuis le debut du script

        Exemple:
            GD.addOperation()  # je reinitialise le compteur
                               # je ne fais rien
            GD.addOperation("Combien vaut mon compteur ?")  # affiche 0
            a = 3  # je fais un truc
            GD.addOperation("et la ?")  # ici il correspond au coup de l affectation
            GD.display()  # je n oublie pas d afficher les logs a la fin.
                          # Cela ajoute une pause et affiche aussi le nombre total
                          # d'operations consommées depuis le debut du script.
        """
        if not condition:
            return
        if text:
            previousOpt = 0
            if not totalCount:
                previousOpt = cls.__opt + 33  # operation consomme par addOperation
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
                cls.__str += f" ({opt2 / System.maxOperations:%} Ops) / {ram2} ({ram2 / System.maxRAM:%} RAM)\n"  # ruff: ignore[line-too-long]
        cls.__ram = System.usedRAM
        cls.__opt = System.operations

    ##
    # display
    ##
    @classmethod
    def display(cls: type[Self]) -> None:
        """Affiche l'ensemble des logs, et genere une pause a chaque appel.

        Il est conseillé de le mettre en fin de script.
        """
        cls.addOperation(
            f"( {Fight.me.tp} TP / {Fight.me.mp} MP left ) total operations",
            short=False, totalCount=True)
        print(cls.__str)  # ruff: ignore[print]
        cls.__str = ""
        cls.__opt = 0
        cls.__ram = 0
        Debug.pause()
