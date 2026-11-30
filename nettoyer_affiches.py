#!/usr/bin/env python3
"""
Supprime les affiches des événements terminés depuis plus de DELAI_JOURS jours.
La date de fin est lue dans le nom du fichier : affiches/AAAA-MM-JJ-nom.jpg.
Appelé par GitHub Actions avant la génération de evenements.html.
"""
import os, re
from datetime import date, timedelta

DELAI_JOURS = 7
DOSSIER = 'affiches'

limite = date.today() - timedelta(days=DELAI_JOURS)
supprimees = 0
if os.path.isdir(DOSSIER):
    for nom in sorted(os.listdir(DOSSIER)):
        m = re.match(r'(\d{4}-\d{2}-\d{2})-', nom)
        if not m:
            continue
        try:
            fin = date.fromisoformat(m.group(1))
        except ValueError:
            continue
        if fin < limite:
            os.remove(os.path.join(DOSSIER, nom))
            print(f'Supprimée : {nom}')
            supprimees += 1
print(f'{supprimees} affiche(s) supprimée(s)')
