# Je danse en ligne (delmtl.ca)

Site statique (GitHub Pages) qui répertorie les soirées et cours de danse en ligne du Grand Montréal.
Toutes les données sont dans `donnees.json`.

## Fonctionnement

- Un push sur `main` qui modifie `donnees.json` déclenche `.github/workflows/sync-sheets.yml` :
  1. les onglets « Soirées » et « Cours » du Google Sheet « Je danse en ligne » sont **entièrement remplacés** par le contenu de `donnees.json` ;
  2. `generer_statique.py` régénère `evenements.html`, puis le bot le pousse sur `main`.
- La page d'accueil (`index.html`) lit directement `donnees.json` ; le Google Sheet n'est qu'une copie.
- Le workflow ne tourne que sur `main` : une branche de travail ne peut pas écraser le Google Sheet.
- Après un push sur `main`, faire `git pull origin main` avant le push suivant (le bot ajoute un commit `evenements.html`).
- Chaque lundi, le workflow tourne aussi automatiquement : il supprime les affiches des événements terminés depuis plus de 7 jours (`nettoyer_affiches.py`) et régénère `evenements.html`.

## Règle permanente : ajout d'un événement

Quand l'utilisatrice ou l'utilisateur envoie une affiche ou une info d'événement :

1. Structurer l'info et l'ajouter à `donnees.json` (`soirees` ou `cours`) en respectant le format existant.
2. Demander **seulement** ce qui manque d'essentiel (heure, prix, dates). Ne rien inventer.
3. Valider le JSON, committer et pousser **directement sur `main`**.
4. Confirmer en une seule phrase.

### Affiches

- Si l'entrée n'a **pas de site Web** (« URL source » vide ou lien Facebook), publier l'affiche et mettre son URL dans « URL source ». Si un site Web existe, le garder : il est toujours supérieur à l'affiche.
- Préparer l'affiche avec `python3 preparer_affiche.py <image> <date-fin AAAA-MM-JJ> <nom-court>` (ex. `2026-12-31 grand-studio-reveillon`). Le script la réduit (1200 px de large max), retire ses métadonnées et l'enregistre dans `affiches/`. Il affiche l'URL à utiliser : `https://delmtl.ca/affiches/<date-fin>-<nom-court>.jpg`.
- La date du nom de fichier est la **dernière** date de l'événement : l'affiche est supprimée automatiquement 7 jours après. Une affiche qui couvre plusieurs dates (calendrier) prend la dernière, et plusieurs entrées peuvent pointer vers la même affiche.
- Publier l'affiche telle quelle, même avec des téléphones, courriels ou visages : les personnes ont accepté sa diffusion. Mais **ne jamais recopier** ces renseignements personnels dans les champs de `donnees.json`.
- Sur le site, le lien s'affiche « Affiche » au lieu de « Source », et l'affiche sert d'image pour Google dans les données structurées.
- Committer l'affiche avec `git add affiches/<fichier>`, dans le même commit que `donnees.json`.

### Sources à surveiller

Profils Facebook où paraissent des annonces d'activités (consultés par l'utilisatrice ou l'utilisateur ; Claude n'a pas accès à Facebook) :

- Marcel Thibault
- Ghislaine Parent
- Serge Fauteux
- Ronald Lacoste
- André Trépanier
- École de danse Hélène Tremblay
- Stéphane Beauchamp
- Carmen Blain
- Michel Bourré

Communication : français du Québec, vouvoiement, termes épicènes, espace avant les deux points mais pas avant `!`, `?` ou `;`.

### Format des entrées

Écrire le fichier avec `json.dump(data, f, ensure_ascii=False, indent=2)`. Toutes les clés sont présentes dans chaque entrée ; une valeur inconnue est une chaîne vide `""`.

**`soirees`** : `Type`, `Organisateur`, `Association`, `Lieu / Centre`, `Adresse`, `Récurrent`, `Jour(s)`, `Heure début`, `Heure fin`, `Date début`, `Date fin`, `Prix`, `Précisions`, `URL source`, `URL association`, `Saison`, `Lieu type`

**`cours`** : `Organisateur`, `Association`, `Lieu / Centre`, `Adresse`, `Jour(s)`, `Heure début`, `Heure fin`, `Date début`, `Date fin`, `Prix`, `Niveau`, `Précisions`, `URL source`, `URL association`, `Saison`, `Lieu type`

Conventions :
- `Type` (soirées) : `En ligne`, `En ligne + sociale`, `Ponctuelle` ou `Récurrente`.
- `Récurrent` : `Oui` ou `Non`. Pour une date unique, `Date début` = `Date fin`.
- `Jour(s)` : `Lundi` … `Dimanche` (majuscule initiale).
- Heures : `19h30`, `21h00`. Dates : `AAAA-MM-JJ`.
- Prix : `10$`, `Gratuit`, `75$ / 10 cours`.
- `Saison` : `Hiver AAAA`, `Printemps AAAA`, `Été AAAA` ou `Automne AAAA` (doit exister dans `ORDRE_SAISONS` de `generer_statique.py`).
- `Lieu type` : `Intérieur` ou `Extérieur`.
- Message de commit descriptif, p. ex. « Ajout soirée Sono danse 15 novembre Terrebonne ».
