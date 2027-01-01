# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Test  de GameDebug"""

from enum import Enum
from types import SimpleNamespace as SN  # ruff: ignore[camel-case-imported-as-acronym]
from typing import NamedTuple

from leekwars.src.py.gamedebug import GD


########################################################################################
# test de GD.add()
########################################################################################
def test_gamedebug_add() -> None:
    a:int = 1
    GD.add(a,"int")
    b:str = "ma chaine"
    GD.add(b,"str")
    c:object = SN(attr1=1,attr2=2)
    GD.add(c,"object")
    d:list[int] = [1,2,3,4,5,6]
    GD.add(d,"list")
    e:dict[str,int] = {"un": 1, "deux": 2, "trois": 3}
    GD.add(e,"dict")
    f:set[int] = {1,2,3}
    GD.add(f,"set")
    g:tuple[int,int,int] = (1,2,3)
    GD.add(g,"tuple")

    class H(Enum):
        UN = 1
        DEUX = 2
    h:H = H.UN
    GD.add(h,"enum")
    GD.add(H,"enum Class")

    class I:  # ruff: ignore[ambiguous-class-name]
        attrParent:int
        attrClasse:int = 2

        def __init__(self):
            self.attrParent = 1

        class SubClass:
            attrSubClasse:int = 3

    class J(I):
        attrEnfant:int
        attrClasseEnfant:int = 4

        def __init__(self):
            self.attrEnfant = 5
            super().__init__()
    GD.add(J,"class")
    GD.add(J.__init__,"method")
    j:J = J()
    GD.add(j,"instance")
    GD.displayMethods(j,"displayMethods of instance")
    GD.displayMethods(J,"displayMethods of class")

    class Stats(NamedTuple):
        min: int
        max: int
        mid: int
    k = Stats(1,2,3)
    GD.add(k,"NamedTuple")

    GD.display()


test_gamedebug_add()
