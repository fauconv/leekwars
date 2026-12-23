from leekwars.src.py.gamedebug import GD
from typing import cast
import copy

class Toto:
    a:int
    def __init__(self):
        self.a = 1

elem:list[Toto] = [Toto(),Toto()]

elem2 = copy.copy(elem)
elem[0].a = 2
print(elem2[0].a)
print(elem[0].a)



GD.display()