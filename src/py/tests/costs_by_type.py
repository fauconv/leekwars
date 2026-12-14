from types import SimpleNamespace as SN
import collections as C
from leekwars.src.py.utils.gamedebug import GameDebug as GD

## creation
GD.addOperation(text="Init")
GD.addOperation(text="\nCreation avec 1 element")
array = [1]
GD.addOperation(text="list")
map = {"un":1}
GD.addOperation(text="dict")
obj = SN(un=1)
GD.addOperation(text="Object")
tup = (1,)
GD.addOperation(text="tuple")
st = {1}
GD.addOperation(text="set")

## creation de 3 elements
GD.addOperation(text="\nCreation 4 elements")
array = [1,2,3,4] # O(3)
GD.addOperation(text="list")
map = {"un":1,"deux":2,"trois":3,"quatre":4 } # O(n)
GD.addOperation(text="dict")
obj = SN(un=1,deux=2,trois=3,quatre=4) # O(n)
GD.addOperation(text="Object")
tup = (1,2,3,4) # O(3)
GD.addOperation(text="tuple")
st = {1,2,3,4}
GD.addOperation(text="set")

## ajout d un element
tup2 = (5,)
GD.addOperation(text="\nAjout")
array.append(5) # O(4)
GD.addOperation(text="append")
array.insert(1,6) # O(5)
GD.addOperation(text="insert")
array.insert(0,7) # O(5)
GD.addOperation(text="insert 2")
map["cinq"] = 5 # O(5)
GD.addOperation(text="dict")
obj.cinq = 5 # O(4)
GD.addOperation(text="Object")
tup += tup2 # O(3)
GD.addOperation(text="tuple")

## ajout de 6 elements
tup2 = (6,7,8,9,10,11)
array2 = [6,7,8,9,10,11]
GD.addOperation(text="\nAjout de 6 elements")
array += array2 # O(3)
GD.addOperation(text="add")
array.extend(array2) # O(4)
GD.addOperation(text="extend")
array = [*array,*array2] # O(5) ?
GD.addOperation(text="*")
tup += tup2 # O(3)
GD.addOperation(text="tuple")

## modification d un element
GD.addOperation(text="\nModification")
array[0] = 7 # O(5)
GD.addOperation(text="list")
map["un"] = 7 # O(5)
GD.addOperation(text="dict")
obj.un = 7 # O(4)
GD.addOperation(text="Object")

## acces a un element
GD.addOperation(text="\nAcces index 2")
a = array[2] # O(5)
GD.addOperation(text="list")
a = map["trois"] # O(5)
GD.addOperation(text="dict")
a = obj.trois # O(4)
GD.addOperation(text="Object")
a = tup[2] # O(5)
GD.addOperation(text="tuple")

## acces a un element
GD.addOperation(text="\nAcces index 0")
a = array[0] # O(5)
GD.addOperation(text="list")
a = map["un"]# O(5)
GD.addOperation(text="dict")
a = obj.un # O(7) ??????
GD.addOperation(text="Object")
a = tup[0] # O(5)
GD.addOperation(text="tuple")

## supression d un element a la fin

## supression d un element au milieu

## count
GD.addOperation(text="\nCount")
a = len(array) # O(5)
GD.addOperation(text="list")
a = len(map) # O(5)
GD.addOperation(text="dict")
a = len(vars(obj)) # O(7)
GD.addOperation(text="Object")
a = len(tup) # O(5)
GD.addOperation(text="tuple")

## ordonnancement
a = [1,2,3,4,5,6,7,8]
a = {"un":1,"deux":2,"trois":3,"quatre":4,"cinq":5}
a = SN(un=1,deux=2,trois=3,quatre=4,cinq=5)
a = (1,2,3,4,5,6,7,8)

## type multiple
a = [1,"deux"]
GD.add(element=a,text="list")
a = {"un":1,"deux":"deux"}
GD.add(element=a,text="dict")
a = SN(un=1,deux="deux")
GD.add(element=a,text="object")
a = (1,"deux")
GD.add(element=a,text="tuple")

## modification d un element indexe par une variable




GD.display()