from types import SimpleNamespace as SN
import collections as C

def myType(element):
    match element:
        case C.deque():
            print("c est un deque")
        case C.ChainMap():
            print("c est un chainmap")
        case C.Counter():
            print("c est un counter")
        case C.OrderedDict():
            print("c est un ordereddict")
        case C.defaultdict():
            print("c est un bytdefaultdict")
        case str():
            print("c est un string")
        case set():
            print("c est un set")
        case tuple():
            print("c est un tuple")
        case list():
            print("c est un list")
        # non implemente
        # case frozendict():
        #    print("c est un frozenset")
        case frozenset():
            print("c est un frozenset")
        case dict():
            print("c est un dict")
        case None:
            print("c est un none")
        case int() | float() | complex():
            print("c est un nombre")
        case bool():
            print("c est un bool")
        case SN():
            print("c est un object sans classe")
        case bytearray() | bytes():
            print("c est un bytes")
        case _:
            print("c est un objet d une classe")
    print("en vrai c est un :" + str(type(element)))

class Toto:
    "ma classe toto"
    
a = C.OrderedDict({"a":1})
myType(a)
print(isinstance(a,dict))
print(dir(a))
a = Toto()
myType(a)
print(isinstance(a,dict))
print(dir(a))
a = 2
myType(a)
print(isinstance(a,dict))
print(dir(a))
a = None
myType(a)
print(isinstance(a,dict))
print(dir(a))
a = [3]
myType(a)
print(isinstance(a,dict))
print(dir(a))
a = SN(toto=3)
myType(a)
print(isinstance(a,dict))
print(dir(a))
a = {"un":1}
myType(a)
print(isinstance(a,dict))
print(dir(a))
a = {1,}
myType(a)
print(isinstance(a,dict))
print(dir(a))

Debug.pause()
