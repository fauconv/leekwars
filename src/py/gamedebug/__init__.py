# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Fichier de configuration du gamedebug.

C'est ici qu'il faut choisir si on active ou pas le debugage en important
"gamedebug" ou "gamenodebug".

gamedebug doit etre importer dans vos fichiers en utilisant la syntax :
    from gamedebug import GD
Ce qui donne acces a l utilisation de la commande GD.

Exemple :
    from gamedebug import GD
    GD.add(MaVariable)
    GD.display()

Pour desactiver les logs sans repasser sur chaque ligne de code,
tout en recuperant un maximum d operation il suffit de de changer la ligne
en commentaire dans ce fichier.
"""

from .gamedebug import GameDebug as GD  # mode actif  # ruff: ignore[camel-case-imported-as-acronym]

# from .gamenodebug import GameNoDebug as GD  # mode inactif

__all__ = ["GD"]
