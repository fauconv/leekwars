from leekwars.src.py.gamedebug import GD

def toto(par:tuple[int,int,int]) -> tuple[int,int,int]:
    return (par[0]+1,par[1]+1,par[2]+1)

def toto2(par:int, par2:int, par3:int) -> tuple[int,int,int]:
    return (par+1,par2+1,par3+1)

def toto3(par:tuple[int,int,int]) -> tuple[int,int,int]:
    (a,b,c) = par
    return (a+1,b+1,c+1)

var:tuple[int,int,int] = (1,2,3)
var1:int = 1
var2:int = 2
var3:int = 3

GD.addOperation()
var = toto(var)
GD.addOperation("tuple")
(var1,var2,var3) = toto2(var1, var2, var3)
GD.addOperation("param")
var = toto3(var)
GD.addOperation("debalage")
GD.display()
