


##
# dict push
##
def dictpush[K, V](dico: dict[K, list[V]], key: K, value: V) -> None:
    """Ajoute un element dans un dict[Any,list[Any]]."""
    if key in dico: dico[key].append(value)
    else: dico[key] = [value]