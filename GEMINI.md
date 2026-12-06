# Conventions du dépôt `cpge-info`

## Mise en forme LaTeX
- **Mise en avant du texte :** privilégier `\textit{...}` (italique) plutôt que `\textbf{...}` pour mettre en valeur une portion de texte dans les énoncés (DS, TD, cours, énigmes).
- **Code en mode mathématique :** utiliser `\mathtt{...}` ou `\texttt{...}` (en échappant `_` par `\_`).
- **Pièges de macros du dépôt (`latex/Macros.tex`) :**
  - Ne jamais placer de `%` non échappé dans un argument de macro (notamment `\tcor{...}`, où `%` commente l'accolade fermante) : utiliser `{\tt ...\%...}` au lieu de `\mintinline` contenant `%`.
  - Ne jamais placer `\comp{...}` à l'intérieur du mode mathématique `$...$` (`\comp` développe `\cor` qui contient `\par`) : placer le mode math à l'intérieur (`\comp{$4$}`) et utiliser `\comp` comme unique contenu d'une cellule de tableau.
  - Toujours laisser une ligne vide (ou `\\`) avant `\begin{algorithm}[H]` pour éviter un débordement horizontal.

## Rédaction des DS et TD (C, OCaml, Python, SQL)
- **En-tête des DS :** reprendre le modèle standard (`\PassOptionsToPackage{dvipsnames,table}{xcolor}`, `\usepackage{DS}`, `\input{\detokenize{/home/fenarius/Travail/Cours/cpge-info/latex/Macros.tex}}`, `\ModeConcours`) avec `\setboolean{corrige}{false}` par défaut pour le sujet.
- **Extraits de code et corrigés :**
  - Placer le code de correction dans des fichiers sources dédiés (`.c`, `.ml`, `.py`) dans le même dossier et les inclure avec `\corpartC`, `\corpartOCaml` ou `\corpartPython` (réserver `\inputpart*` à l'énoncé). Pour `\corpartOCaml`, laisser le code en **taille normale** (`{}{}`, ne pas utiliser `\small`).
  - Après toute édition d'un fichier source inclus, **revérifier systématiquement toutes les plages de lignes** des `\corpart*` et `\inputpart*` dans le `.tex`.
  - Toujours compiler/exécuter et tester par assertions le code produit avant livraison (`gcc -Wall -Wextra -Werror`, `ocaml`, `python3`, `sqlite3`).
- **Style C :** définir les types structurés avec `struct nom_s { ... }; typedef struct nom_s nom;` et choisir des noms de champs distincts des indices de boucle usuels (ex. `fst`/`snd` plutôt que `i`/`j`).

## Environnements et scripts du dépôt
- **Python (MkDocs, `ezodf`, `notes.py`) :** utiliser `/home/fenarius/Travail/mkdocs-env/bin/python3` (et non `/usr/bin/python3`).
- **Fiches de résultats (`docs/mp2i/Evaluations/DS/notes.py`) :** conserver l'encadré *Statistiques des notes* (boîte à moustaches) épuré, sans ajouter de légende en dessous.
