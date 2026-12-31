# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Fonctions utilitaires."""


##
# dictpush
##
def dictpush[K, V](dico: dict[K, list[V]], key: K, value: V) -> None:
    """Ajoute 'value' à la liste associée à 'key' dans le dictionnaire 'dico'.

    Si 'key' n'existe pas dans le dictionnaire, une nouvelle liste est créée.
    """
    if key in dico:
        dico[key].append(value)
    else:
        dico[key] = [value]


##
# dictfirst
##
def dictfirst[K, V, T](dico:dict[V,K], defaultValue:T = None) -> K | T:
    """Retourne le premier element d'un dict.

    Args:
        dico : Le dictionnaire.
        defaultValue (optional): La valeur par défaut à retourner si le dico est vide.

    Returns:
        Le premier element du dictionnaire ou la valeur par défaut.
    """
    for ret in dico.values():
        return ret
    return defaultValue
