# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

from enum import Enum
from types import SimpleNamespace as SN  # ruff: ignore[camel-case-imported-as-acronym]

from leekwars.src.py.gamedebug import GD

# creation
GD.addOperation("\nCreation")
GD.addOperation("Null")
array = []  # ordonne O(3)
GD.addOperation("list")
mapp = {}  # dans l ordre d insertion mais pas triable O(3)
GD.addOperation("dict")
obj = SN()  # surement dans l ordre d insertion -> a tester O(4)
GD.addOperation("object anonyme")
tup = ()  # ordonne / non modifiable / immuable O(3)
GD.addOperation("tuple")

# creation de 5 elements
GD.addOperation("\nCreation x5")
array = [1,2,3,4,5]  # O(3)
GD.addOperation("list")
mapp = {"un":1,"deux":2,"trois":3,"quatre":4,"cinq":5}  # O(n)
GD.addOperation("dict")
obj = SN(un=1,deux=2,trois=3,quatre=4,cinq=5)  # O(n)
GD.addOperation("object anonyme")
tup = (1,2,3,4,5)  # O(3)
GD.addOperation("tuple")

# ajout d un element
tup2 = (6,)
GD.addOperation("\nAjout")
array.append(6)  # O(4)
GD.addOperation("append at end in list")
array.insert(0,0)  # O(5)
GD.addOperation("insert at start in list")
array.insert(4,7)  # O(5)
GD.addOperation("insert at middle in list")
mapp["six"] = 6  # O(5)
GD.addOperation("dict")
obj.six = 6  # O(4)
GD.addOperation("Object anonyme")
tup += tup2  # O(3)
GD.addOperation("tuple")

# ajout de 6 elements
tup2 = (7,8,9,10,11,12)
array2 = [7,8,9,10,11,12]
array3 = array4 = array
GD.addOperation("\nAjout de 6 elements")
array += array2  # O(3)
GD.addOperation("append at end in list (add)")
array.extend(array2)  # O(4)
GD.addOperation("append at end in list (extend)")
array3 = array3[:3] + array2 + array3[3:]  # O(n) (13)
GD.addOperation("insert at middle in list (concat)")
for el in reversed(array2):  # O(n) (40)
    array4.insert(3, el)
GD.addOperation("insert at middle in list (for)")
tup += tup2  # O(3)
GD.addOperation("tuple")

# modification d un element
GD.addOperation("\nModification d'un element")
array[4] = 77   # O(5)
GD.addOperation("list")
mapp["quatre"] = 77  # O(5)
GD.addOperation("dict")
obj.un = 7  # O(4)
GD.addOperation("Object")

# acces a un element
GD.addOperation("\nAcces index 2")
a = array[2]  # O(5)
GD.addOperation("list")
a = mapp["trois"]  # O(5)
GD.addOperation("dict")
a = obj.trois  # O(4)
GD.addOperation("Object")
a = tup[2]  # O(5)
GD.addOperation("tuple")

# acces a un element
GD.addOperation("\nAcces index 0")
a = array[0]  # O(5)
GD.addOperation("list")
a = mapp["un"]  # O(5)
GD.addOperation("dict")
a = obj.un  # O(4)
GD.addOperation("Object")
a = tup[0]  # O(5)
GD.addOperation("tuple")

# supression d un element a la fin

# supression d un element au milieu

# count
GD.addOperation("\nCount")
a = len(array)  # O(5)
GD.addOperation("list")
a = len(mapp)  # O(5)
GD.addOperation("dict")
a = len(obj.__dict__)  # O(6)
GD.addOperation("Object")
a = len(tup)   # O(5)
GD.addOperation("tuple")

# iteration sur un dictionnaire
a = {"un":1,"deux":2,"trois":3,"quatre":4,"quatr":4,"quat":4,"qua":4,"qu":4,"q":4,
     "uatre":4,"atre":4,"tre":4,"re":4,"e":4,"qutre":4,"qure":4,"que":4,"qre":4,
     "qe":4,"quare":4,"quae":4,"qtre":4,"kjj":6}
cnt = 0
GD.addOperation("\nComment iterer sur un dict")
for key, value in a.items():  # O(n)
    z = key + str(value)
GD.addOperation("items")
for key in a:              # O(n)-1
    z = key + str(a[key])
GD.addOperation("key")

# test de copie
a = {"un":1,"deux":2,"trois":3,"quatre":4,"quatr":4,"quat":4,"qua":4,"qu":4,"q":4,
     "uatre":4,"atre":4,"tre":4,"re":4,"e":4,"qutre":4,"qure":4,"que":4,"qre":4,
     "qe":4,"quare":4,"quae":4,"qtre":4,"kjj":6}
c = [1,2,3,4,5,6,7,8,9,1,1,2,3,4,56,7,8,9,1,2,3,4,5,6,7,8,9,10]
d = (1,2,3,4,5,6,7,8,9,10,11,12,13)
GD.addOperation("\nvitesse de copie")
b = a.copy()  # O(4) WTF !!!!!
GD.addOperation("via copie de dict")
b = dict(a)  # O(n)
GD.addOperation("via constructuer de dict")
b = c.copy()  # O(4) WTF !!!!!
GD.addOperation("via copie de list")
b = list(c)  # O(5) WTF !!!!!
GD.addOperation("via constructuer de list")
b = c[:]  # O(5) WTF !!!!!  # ruff: ignore[slice-copy]
GD.addOperation("via slicing de list")
b = d  # O(3)
GD.addOperation("via tupple")


# divers
class Toto:
    id:int
    cell:Cell
    class Tutu(Enum):
        A = 1
        B = 2

    def __init__(self):
        pass

    def sansParam(self):
        self.cell = Field.cellFromXY(0,0)
        self.id = self.cell.id

    def avecParam(self, idd:int):
        self.cell = Field.cellFromXY(0,0)
        self.id = idd


class Tutu2(Enum):
    A = 1
    B = 2


a = Toto()
GD.addOperation("reinit")
a.sansParam()  # O(21)
GD.addOperation("sans param")
a.avecParam(306)  # O(20)
GD.addOperation("avec param")
b = isinstance(a, Toto)  # O(6)  # pyright: ignore[reportUnnecessaryIsInstance]
GD.addOperation("isinstance")
b = a.__class__.__name__ == "Toto"  # O(7)
GD.addOperation("classe name")
b = Toto.Tutu.A  # O(7)
GD.addOperation("constante sous classe")
b = Tutu2.A  # O(4)
GD.addOperation("constante direct")

GD.display()
