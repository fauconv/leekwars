from typing import Any


##
# dict push
##
def dictpush(dico:dict[Any,list[Any]],key:Any, value:Any):
    """Ajoute un element dans un dict[object,list[object]]."""
    if key in dico: dico[key].append(value)
    else: dico[key] = [value]