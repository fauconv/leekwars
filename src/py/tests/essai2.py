from leekwars.src.py.gamedebug import GD
from copy import deepcopy

appliedEffectByCategories:dict[int,dict[int,list[list[int | bool]]]]

source = {1:{1:[[1,2,3,4],[1,2,3,4],[1,2,3,4],[1,2,3,4]],2:[[1,2,3,4],[1,2,3,4],[1,2,3,4],[1,2,3,4]]}}

GD.addOperation()
appliedEffectByCategories = deepcopy(source)
GD.add(appliedEffectByCategories,"app", depth=4)
GD.addOperation("deepcopy")
appliedEffectByCategories = {cat: {k: [eff[:] for eff in v] for k, v in effects.items()} for cat, effects 
in source.items()}
GD.add(appliedEffectByCategories,"app2", depth=4)
GD.addOperation("comprehensive")





GD.display()