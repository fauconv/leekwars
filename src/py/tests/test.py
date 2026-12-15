from leekwars.src.py.utils.gamedebug import GameDebug as GD


a = {"un":1,"deux":2,"trois":3,"quatre":4,"quatr":4,"quat":4,"qua":4,"qu":4,"q":4,"uatre":4,"atre":4,"tre":4,"re":4,"e":4,"qutre":4,"qure":4,"que":4,"qre":4,"qe":4,"quare":4,"quae":4,"qtre":4,"qre":4,"kjj":6}

GD.addOperation(text="init", short=True)
print(iter(a))
GD.addOperation(text="iter", short=True)
print(a.__iter__().__next__())
GD.addOperation(text="__iter__", short=True)


GD.display()