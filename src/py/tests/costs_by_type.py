from types import SimpleNamespace as SN
from leekwars.src.py.utils.gamedebug import GameDebug as GD

## creation
GD.addOperation(text="\nCreation", short=True)
array = [] # ordonne
GD.addOperation(text="list", short=True)
map = {} # dans l ordre d insertion mais pas triable
GD.addOperation(text="dict", short=True)
obj = SN() # surement dans l ordre d insertion -> a tester
GD.addOperation(text="object anonyme", short=True)
tup = () # ordonne / non modifiable / immuable
GD.addOperation(text="tuple", short=True)

## creation de 5 elements
GD.addOperation(text="\nCreation x5", short=True)
array = [1,2,3,4,5] # O(3)
GD.addOperation(text="list", short=True)
map = {"un":1,"deux":2,"trois":3,"quatre":4,"cinq":5} # O(n)
GD.addOperation(text="dict", short=True)
obj = SN(un=1,deux=2,trois=3,quatre=4,cinq=5) # O(n)
GD.addOperation(text="object anonyme", short=True)
tup = (1,2,3,4,5) # O(3)
GD.addOperation(text="tuple", short=True)

## ajout d un element
tup2 = (6,)
GD.addOperation(text="\nAjout", short=True)
array.append(6) # O(4)
GD.addOperation(text="append at end in list", short=True)
array.insert(0,0) # O(5)
GD.addOperation(text="insert at start in list", short=True)
array.insert(4,7) # O(5)
GD.addOperation(text="insert at middle in list", short=True)
map["six"] = 6 # O(5)
GD.addOperation(text="dict", short=True)
obj.six = 6 # O(4)
GD.addOperation(text="Object anonyme", short=True)
tup += tup2 # O(3)
GD.addOperation(text="tuple", short=True)

## ajout de 6 elements
tup2 = (7,8,9,10,11,12)
array2 = [7,8,9,10,11,12]
array3 = array4 = array
GD.addOperation(text="\nAjout de 6 elements", short=True)
array += array2 # O(3)
GD.addOperation(text="append at end in list (add)", short=True)
array.extend(array2) # O(4)
GD.addOperation(text="append at end in list (extend)", short=True)
array3 = array3[:3] + array2 + array3[3:] # O(n) (13)
GD.addOperation(text="insert at middle in list (concat)", short=True)
for el in reversed(array2): # O(n) (40)
    array4.insert(3, el)
GD.addOperation(text="insert at middle in list (for)", short=True)
tup += tup2 # O(3)
GD.addOperation(text="tuple", short=True)

## modification d un element
GD.addOperation(text="\nModification d'un element", short=True)
array[4] = 77 # O(5)
GD.addOperation(text="list", short=True)
map["quatre"] = 77 # O(5)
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
a = map["un"] # O(5)
GD.addOperation(text="dict", short=True)
a = obj.un # O(6) WTF !!!!!!!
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
a = len(obj.__dict__) # O(6)
GD.addOperation(text="Object", short=True)
a = len(tup) # O(5)
GD.addOperation(text="tuple", short=True)

## iteration sur un dictionnaire
a = {"un":1,"deux":2,"trois":3,"quatre":4,"quatr":4,"quat":4,"qua":4,"qu":4,"q":4,"uatre":4,"atre":4,"tre":4,"re":4,"e":4,"qutre":4,"qure":4,"que":4,"qre":4,"qe":4,"quare":4,"quae":4,"qtre":4,"qre":4,"kjj":6}
cnt = 0
GD.addOperation(text="\nComment iterer sur un dict", short=True)
for key, value in a.items():
    z = key+str(value)
GD.addOperation(text="items", short=True)
for key in a:
    z = key+str(a[key])
GD.addOperation(text="key", short=True)

## test de copie
a = {"un":1,"deux":2,"trois":3,"quatre":4,"quatr":4,"quat":4,"qua":4,"qu":4,"q":4,"uatre":4,"atre":4,"tre":4,"re":4,"e":4,"qutre":4,"qure":4,"que":4,"qre":4,"qe":4,"quare":4,"quae":4,"qtre":4,"qre":4,"kjj":6}
c = [1,2,3,4,5,6,7,8,9,1,1,2,3,4,56,7,8,9,1,2,3,4,5,6,7,8,9,10]
d = (1,2,3,4,5,6,7,8,9,10,11,12,13)
GD.addOperation(text="\nvitesse de copie", short=True)
b = a.copy() # O(4) WTF !!!!!
GD.addOperation(text="via copie de dict", short=True)
b = dict(a) # O(n)
GD.addOperation(text="via constructuer de dict", short=True)
b = c.copy() # O(4) WTF !!!!!
GD.addOperation(text="via copie de list", short=True)
b = list(c) # O(5) WTF !!!!!
GD.addOperation(text="via constructuer de list", short=True)
b = c[:] # O(5) WTF !!!!!
GD.addOperation(text="via slicing de list", short=True)
b = d # O(3)
print(b)
GD.addOperation(text="via tupple", short=True)

GD.display()