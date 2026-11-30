#!/usr/bin/env python3
"""
Prépare une affiche pour le site : redimensionne, compresse et enregistre dans affiches/.

Usage : python3 preparer_affiche.py <image> <date-fin AAAA-MM-JJ> <nom-court>
Exemple : python3 preparer_affiche.py affiche.jpg 2026-12-31 grand-studio-reveillon

Le nom du fichier commence par la date de fin de l'événement : nettoyer_affiches.py
s'en sert pour supprimer l'affiche une fois l'événement passé.
Affiche l'URL à mettre dans « URL source ».
"""
import re, sys, os, subprocess
from datetime import date

LARGEUR_MAX = 1200
QUALITE = 80

if len(sys.argv) != 4:
    sys.exit(__doc__)

source, date_fin, nom = sys.argv[1:]
date.fromisoformat(date_fin)  # erreur si la date est invalide
if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', nom):
    sys.exit("Nom court : lettres minuscules sans accents, chiffres et tirets seulement.")

os.makedirs('affiches', exist_ok=True)
cible = f'affiches/{date_fin}-{nom}.jpg'

# ImageMagick : largeur max, métadonnées (EXIF) retirées, JPEG progressif
subprocess.run(['convert', source, '-auto-orient', '-resize', f'{LARGEUR_MAX}x>', '-strip',
                '-quality', str(QUALITE), '-interlace', 'JPEG', cible], check=True)

print(f'{cible} ({os.path.getsize(cible) // 1024} Ko)')
print(f'URL source : https://delmtl.ca/{cible}')
