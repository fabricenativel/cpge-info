---
name: compile-latex-pstricks
description: >-
  Compile les documents LaTeX du dépôt cpge-info (DS, TD, Cours, Énigmes,
  fiches de résultats) utilisant PSTricks et minted via la chaîne
  latex -> dvips -> ps2pdf dans un répertoire temporaire isolé. À utiliser dès
  qu'un fichier .tex du dépôt doit être compilé en PDF (sujet et/ou corrigé).
---

# Compilation LaTeX / PSTricks isolée (`cpge-info`)

Les classes et macros du dépôt (`DS.sty`, `Act.sty`, `Cours.sty`, `\psBoxplot`,
`\rnode`, `minted`) reposent sur **PSTricks** : `pdflatex` échoue. Par ailleurs,
VS Code LaTeX Workshop peut recompiler en parallèle un fichier `.tex` du workspace
et corrompre les fichiers intermédiaires (`.aux`, `.dvi`, `.ps`).

## Procédure

1. **Isoler la compilation** dans un `tempfile.TemporaryDirectory()`.
2. **Copier les dépendances locales** du dossier du `.tex` dans le répertoire
   temporaire (fichiers `.c`, `.ml`, `.py`, images `.eps`/`.png` inclus par le
   document).
3. **Exécuter la chaîne de compilation** dans le répertoire temporaire :
   - **3 passes** de `latex -interaction=nonstopmode -shell-escape <fichier>.tex`
     (nécessaires pour stabiliser `\pageref{LastPage}` et les références).
   - `dvips -q <fichier>.dvi -o <fichier>.ps`
   - `ps2pdf -dALLOWPSTRANSPARENCY <fichier>.ps <fichier>.pdf`
4. **Recopier uniquement le PDF final** vers le dossier cible.
5. **Pour les DS/TD avec bascule `\setboolean{corrige}{false}` :**
   - Compiler la version sujet (`DS<n>.pdf`) en forçant `false` en mémoire ;
   - Produire la version corrigée (`DS<n>-Correction.pdf`) en forçant `true` en
     mémoire avant de lancer la même chaîne isolée (sans écraser le réglage du
     `.tex` source).

## Validation obligatoire

1. Vérifier que le log LaTeX ne comporte **aucune erreur** et **0 avertissement
   `Overfull \hbox`** (sinon ajuster la mise en page).
2. Contrôler le nombre de pages final avec `pdfinfo`.
3. Pour toute modification visuelle ou de mise en page importante, rendre les
   pages avec `pdftoppm -png -r 120` dans `/tmp/`, les inspecter visuellement,
   puis supprimer les PNG temporaires.
