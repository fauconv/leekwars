from types import SimpleNamespace as SN
import collections as C
from leekwars.src.py.utils.gamedebug import GameDebug as GD

## creation
GD.addOperation(text="Init", short=True)
GD.addOperation(text="\nCreation avec 1 element", short=True)
array = [1]
GD.addOperation(text="list", short=True)
map = {"un":1}
GD.addOperation(text="dict", short=True)
obj = SN(un=1)
GD.addOperation(text="Object", short=True)
tup = (1,)
GD.addOperation(text="tuple", short=True)
st = {1}
GD.addOperation(text="set", short=True)
print(type(st).__name__)
GD.addOperation(text="type", short=True)
print(st.__class__.__name__)
GD.addOperation(text="class", short=True)

## creation de 3 elements
GD.addOperation(text="\nCreation 4 elements", short=True)
array = [1,2,3,4] # O(3)
GD.addOperation(text="list", short=True)
map = {"un":1,"deux":2,"trois":3,"quatre":4 } # O(n)
GD.addOperation(text="dict", short=True)
obj = SN(un=1,deux=2,trois=3,quatre=4) # O(n)
GD.addOperation(text="Object", short=True)
tup = (1,2,3,4) # O(3)
GD.addOperation(text="tuple", short=True)
st = {1,2,3,4}
GD.addOperation(text="set", short=True)

## ajout d un element
tup2 = (5,)
GD.addOperation(text="\nAjout", short=True)
array.append(5) # O(4)
GD.addOperation(text="append", short=True)
array.insert(1,6) # O(5)
GD.addOperation(text="insert", short=True)
array.insert(0,7) # O(5)
GD.addOperation(text="insert 2", short=True)
map["cinq"] = 5 # O(5)
GD.addOperation(text="dict", short=True)
obj.cinq = 5 # O(4)
GD.addOperation(text="Object", short=True)
tup += tup2 # O(3)
GD.addOperation(text="tuple", short=True)

## ajout de 6 elements
tup2 = (6,7,8,9,10,11)
array2 = [6,7,8,9,10,11]
GD.addOperation(text="\nAjout de 6 elements", short=True)
array += array2 # O(3)
GD.addOperation(text="add", short=True)
array.extend(array2) # O(4)
GD.addOperation(text="extend", short=True)
array = [*array,*array2] # O(5) ?
GD.addOperation(text="*", short=True)
tup += tup2 # O(3)
GD.addOperation(text="tuple", short=True)

## modification d un element
GD.addOperation(text="\nModification", short=True)
array[0] = 7 # O(5)
GD.addOperation(text="list", short=True)
map["un"] = 7 # O(5)
GD.addOperation(text="dict", short=True)
obj.un = 7 # O(4)
GD.addOperation(text="Object", short=True)

## acces a un element
GD.addOperation(text="\nAcces index 2", short=True)
a = array[2] # O(5)
GD.addOperation(text="list", short=True)
a = map["trois"] # O(5)
GD.addOperation(text="dict", short=True)
a = obj.trois # O(4)
GD.addOperation(text="Object", short=True)
a = tup[2] # O(5)
GD.addOperation(text="tuple", short=True)

## acces a un element
GD.addOperation(text="\nAcces index 0", short=True)
a = array[0] # O(5)
GD.addOperation(text="list", short=True)
a = map["un"]# O(5)
GD.addOperation(text="dict", short=True)
a = obj.un # O(7) ??????
GD.addOperation(text="Object", short=True)
a = tup[0] # O(5)
GD.addOperation(text="tuple", short=True)

## supression d un element a la fin

## supression d un element au milieu

## count
GD.addOperation(text="\nCount", short=True)
a = len(array) # O(5)
GD.addOperation(text="list", short=True)
a = len(map) # O(5)
GD.addOperation(text="dict", short=True)
a = len(vars(obj)) # O(7)
GD.addOperation(text="Object", short=True)
a = len(tup) # O(5)
GD.addOperation(text="tuple", short=True)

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

## iteration sur un dictionnaire
a = {"un":1,"deux":2,"trois":3,"quatre":4,"quatr":4,"quat":4,"qua":4,"qu":4,"q":4,"uatre":4,"atre":4,"tre":4,"re":4,"e":4,"qutre":4,"qure":4,"que":4,"qre":4,"qe":4,"quare":4,"quae":4,"qtre":4,"qre":4,"kjj":6}
cnt = 0
GD.addOperation(text="Init", short=True)
for key, value in a.items():
    z = key+str(value)
GD.addOperation(text="items", short=True)
for key in a:
    z = key+str(a[key])
GD.addOperation(text="key", short=True)
print(a)
GD.display()