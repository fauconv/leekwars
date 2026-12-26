# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Fonctions utilitaires."""

##
# dictpush
##
def dictpush[K, V](dico: dict[K, list[V]], key: K, value: V) -> None:
    """Ajoute un element dans un dict[Any,list[Any]]."""
    if key in dico: dico[key].append(value)
    else: dico[key] = [value]

##
# dictfirst 
##
def dictfirst[K, V, T](dico:dict[V,K], defaultValue:T = None) -> K | T:
    """Retourne le premier element d'un dict."""
    for ret in dico.values():
        return ret
    return defaultValue
