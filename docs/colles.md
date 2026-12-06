hide: - navigation in liens.md

# Programme de colles

## Semaines du 07/09 et du 14/09



??? note "Chapitres concernés"
    * [**C0 - Systèmes d'exploitation et environnement Linux**](https://fabricenativel.github.io/cpge-info/mp2i/systemes/) : 
        * [Cours](https://fabricenativel.github.io/cpge-info/mp2i/Cours/C0/C0-cours.pdf) 
        * [TD](https://fabricenativel.github.io/cpge-info/mp2i/TD/TD0.pdf)
        * [TP](https://fabricenativel.github.io/cpge-info/mp2i/systemes/#travaux-pratiques)
    * [**C1 - Premiers pas en langage C**](https://fabricenativel.github.io/cpge-info/mp2i/introC/) :
        * [Cours](https://fabricenativel.github.io/cpge-info/mp2i/Cours/C1/C1-cours.pdf)
        * [TD](https://fabricenativel.github.io/cpge-info/mp2i/TD/TD1.pdf)
        * [TP](https://fabricenativel.github.io/cpge-info/mp2i/introC/#travaux-pratiques)

??? rappel "Notions du [programme officiel](https://fabricenativel.github.io/cpge-info/officiel/programme.pdf) abordées"
    * *Section 5.2* - Gestion des fichiers : organisation hiérarchique, liens physiques et symboliques, accès, droits et attributs. Flux standard (`stdin`, `stdout`, `stderr`). Redirection et tubes (*pipe*).
    * *Annexe A* et *Section 5.1* - Langage C : Traits généraux, définitions et types de base, tableaux statiques, chaînes de caractères, structures de contrôle.


* **En environnement Linux :**
    * Déterminer des chemins absolus ou relatifs dans une arborescence donnée.
    * Calculer ou modifier les permissions d'un fichier en octal et en symbolique (`chmod`).
    * Expliquer la différence entre un lien physique et un lien symbolique (partage d'inode vs pointeur de chemin, effet de la suppression de la cible).
    * Écrire une ligne de commande combinant plusieurs filtres (`ls`, `grep`, `head`, `tail`, `wc`) à l'aide de tubes (*pipe*) et de redirections.
* **En langage C :**
    * Prévoir le résultat et le type d'une expression arithmétique ou logique (division entière, conversion de type, évaluation paresseuse).
    * Écrire une fonction C réalisant un traitement élémentaire sur des nombres (somme, factorielle, test de divisibilité, suite récurrente).
    * Parcourir un tableau statique 1D pour calculer une somme, trouver le maximum ou tester la présence d'une valeur.
    * Manipuler une chaîne de caractères en s'appuyant sur le caractère sentinelle `'\0'` (calculer sa longueur, la renverser, tester si elle est un palindrome).
    * Identifier les risques de comportement indéfini (dépassement d'indice de tableau, variable non initialisée).

    

---

## Semaines du 21/09 et du 28/09

??? note "Chapitres concernés"
    * Les chapitres [C0](https://fabricenativel.github.io/cpge-info/mp2i/systemes/) et [C1](https://fabricenativel.github.io/cpge-info/mp2i/introC/) des semaines précédentes
    * Le chapitre [**C2 - Discipline de programmation**](https://fabricenativel.github.io/cpge-info/mp2i/discipline/) :
        * [Cours](https://fabricenativel.github.io/cpge-info/mp2i/Cours/C2/C2-cours.pdf)
        * [TD](https://fabricenativel.github.io/cpge-info/mp2i/TD/TD2.pdf)
        * [TP](https://fabricenativel.github.io/cpge-info/mp2i/discipline/#travaux-pratiques)

??? rappel "Notions du [programme officiel](https://fabricenativel.github.io/cpge-info/officiel/programme.pdf) abordées"
    * *Section 1.1* - Algorithmes et programmes : terminaison, correction partielle et totale, variant, invariant de boucle.
    * *Section 1.2* - Discipline de programmation : spécification (données attendues en entrée, fournies en sortie/retour), préconditions, postconditions, programmation défensive et assertions (`assert`).
    * *Section 1.3* - Validation, test : jeu de tests associé à un programme, graphe de flot de contrôle, chemins faisables, critères de couverture (sommets, arcs), test des conditions.


* Validation, jeu de tests, graphe de flot de contrôle. Préconditions, instructions `assert`.
* Terminaison et correction d'algorithmes simples. Les variants et invariants pourront être suggérés aux élèves. Exemples traités en cours/TD : multiplication par additions successives, quotient et reste dans la division euclidienne, recherche du premier diviseur supérieur ou égal à deux d'un entier.

---

## Semaines du 26/10 et du 02/11

??? note "Chapitres concernés"
    * Les chapitres [C0](https://fabricenativel.github.io/cpge-info/mp2i/systemes/), [C1](https://fabricenativel.github.io/cpge-info/mp2i/introC/) et [C2](https://fabricenativel.github.io/cpge-info/mp2i/discipline/) des semaines précédentes
    * Le chapitre [**C3 - Pointeurs et types structurés**](https://fabricenativel.github.io/cpge-info/mp2i/pointeurs/) :
        * [Cours](https://fabricenativel.github.io/cpge-info/mp2i/Cours/C3/C3-cours.pdf)
        * [TD](https://fabricenativel.github.io/cpge-info/mp2i/TD/TD3.pdf)
        * [TP](https://fabricenativel.github.io/cpge-info/mp2i/pointeurs/#travaux-pratiques)
    * Le chapitre [**C4 - Arithmétique des ordinateurs**](https://fabricenativel.github.io/cpge-info/mp2i/arithmetique/) :
        * [Cours](https://fabricenativel.github.io/cpge-info/mp2i/Cours/C4/C4-cours.pdf)
        * [TD](https://fabricenativel.github.io/cpge-info/mp2i/TD/TD4.pdf)
        * [TP](https://fabricenativel.github.io/cpge-info/mp2i/arithmetique/#travaux-pratiques)

??? rappel "Notions du [programme officiel](https://fabricenativel.github.io/cpge-info/officiel/programme.pdf) abordées"
    * *Section 3.1* et *Section 5.1* - Gestion de la mémoire et types de données : organisation de la mémoire (pile et tas), portée syntaxique et durée de vie des variables. Pointeurs, allocation dynamique (`malloc`, `free`, `sizeof`, pointeur `NULL`, fuites mémoire). Types structurés (`struct`, `typedef`, accès `.` et `->`). Tableaux dynamiques unidimensionnels et multidimensionnels (linéarisation ou tableau de pointeurs).
    * *Annexe A* - Éléments du langage C : passage des paramètres par valeur (simulation du passage par adresse à l'aide de pointeurs), arguments de la ligne de commande (`int argc, char* argv[]`), compilation séparée et fichiers d'en-tête (rôle du `.h`, gardes d'inclusion `#ifndef`, `#define`, `#endif`, production d'exécutables), manipulation élémentaire de fichiers texte (`fopen`, `fclose`, `fprintf`, `fscanf`).
    * *Section 1.1* et *Annexe A* - Arithmétique des ordinateurs et représentation des données :
        * Représentation des entiers naturels en base 2 et 16, conversions, algorithme des divisions successives.
        * Représentation des entiers relatifs en complément à deux sur $n$ bits, calcul de l'opposé, plage de valeurs représentables $[-2^{n-1}, 2^{n-1}-1]$, dépassement de capacité (*overflow*), types entiers signés et non signés (`int8_t`, `uint8_t`, `int32_t`, etc.).
        * Représentation des caractères : codage ASCII, type `char`.
        * Nombres en virgule flottante : norme IEEE-754 (formats simple et double précision, bit de signe, exposant décalé, mantisse normalisée), nombres dyadiques.
        * Conséquences de l'arithmétique flottante : erreurs d'arrondi, absorption et annulation catastrophique, non-associativité de l'addition, test d'égalité avec tolérance $\varepsilon$.


* **Pointeurs et gestion de la mémoire (C3) :**
    * Expliquer l'organisation de la mémoire d'un programme (pile d'exécution, tas, zone statique/globale) ainsi que la portée et la durée de vie des variables.
    * Suivre et tracer l'état de la mémoire (adresses et valeurs des variables et des pointeurs) lors de l'exécution d'un code C manipulant des pointeurs (`&`, `*`, réaffectation).
    * Écrire une fonction modifiant une ou plusieurs variables de la fonction appelante via des pointeurs (simulation du passage par adresse : échange de deux valeurs, renvoi simultané du quotient et du reste de la division euclidienne, calcul simultané du minimum et du maximum d'un tableau).
    * Identifier les erreurs courantes et les comportements indéfinis : déréférencement d'un pointeur non initialisé ou valant `NULL`, retour de l'adresse d'une variable locale allouée sur la pile, déréférencement après libération (*dangling pointer*), fuite mémoire (*memory leak*).
    * Allouer et libérer dynamiquement un tableau 1D sur le tas (`malloc`, `sizeof`, `free`) avec vérification systématique de l'allocation (`assert` ou test de `NULL`).
    * Expliquer la représentation d'une matrice par un tableau linéarisé de taille $n \times p$ (accès à l'élément $(i,j)$ par `tab[i * p + j]`).
* **Types structurés, fichiers et modularité (C3) :**
    * Définir un type structuré avec `struct` et `typedef`, déclarer et initialiser une variable de ce type, accéder aux champs avec l'opérateur `.` ou `->` selon qu'il s'agit d'une variable de type structure ou d'un pointeur vers une structure.
    * Récupérer et convertir des arguments passés sur la ligne de commande (`int argc, char* argv[]`, utilisation de `atoi`).
    * Ouvrir, lire, écrire et fermer un fichier texte en langage C (`fopen` en mode `"r"` ou `"w"`, `fclose`, `fprintf`, `fscanf`).
* **Arithmétique des ordinateurs et représentation des données (C4) :**
    * Convertir un entier naturel entre les représentations décimale, binaire et hexadécimale (à la main ou en programmant l'algorithme des divisions successives).
    * Déterminer la représentation en complément à deux sur $p$ bits d'un entier relatif et retrouver la valeur d'un mot binaire signé. Connaître la plage des entiers représentables sur $p$ bits : $[-2^{p-1}, 2^{p-1}-1]$.
    * Effectuer des additions en binaire signé et identifier les cas de dépassement de capacité (*overflow* / *underflow*) sur des entiers signés ou non signés (`uint8_t`, `int8_t`).
    * Expliquer le principe du codage des caractères en ASCII et la manipulation du type `char`.
    * Décrire la norme IEEE-754 pour les flottants (en simple et double précision) : répartition des bits (signe, exposant décalé avec biais, mantisse avec bit implicite $1$).
    * Coder et décoder un nombre flottant au format IEEE-754 simple précision (sur des nombres dyadiques simples).
    * Expliquer les limites de l'arithmétique flottante : finitude de la précision, erreurs d'arrondi, non-associativité de l'addition, phénomène d'absorption et d'annulation, nécessité de comparer deux flottants à une tolérance $\varepsilon$ près (`fabs(a - b) < eps`).

---

## Semaines du 09/11 et du 16/11

??? note "Chapitres concernés"
    * Les chapitres [C0](https://fabricenativel.github.io/cpge-info/mp2i/systemes/), [C1](https://fabricenativel.github.io/cpge-info/mp2i/introC/), [C2](https://fabricenativel.github.io/cpge-info/mp2i/discipline/), [C3](https://fabricenativel.github.io/cpge-info/mp2i/pointeurs/) et [C4](https://fabricenativel.github.io/cpge-info/mp2i/arithmetique/) des semaines précédentes
    * Le chapitre [**C5 - Récursivité**](https://fabricenativel.github.io/cpge-info/mp2i/recursivite/) :
        * [Cours](https://fabricenativel.github.io/cpge-info/mp2i/Cours/C5/C5-cours.pdf)
        * [TD](https://fabricenativel.github.io/cpge-info/mp2i/TD/TD5.pdf)
        * [TP](https://fabricenativel.github.io/cpge-info/mp2i/recursivite/#travaux-pratiques)

??? rappel "Notions du [programme officiel](https://fabricenativel.github.io/cpge-info/officiel/programme.pdf) abordées"
    * *Section 2* - Récursivité et induction : Récursivité d'une fonction, cas de base et cas récursif. Récursivité croisée (mutuelle). Organisation des activations sous forme d'arbre en cas d'appels multiples, chevauchement d'appels. Récursivité terminale et utilisation d'un accumulateur. Mise en œuvre machine : pile d'exécution, blocs d'activation, contexte, risque de débordement de pile (*stack overflow*).
    * *Section 1.1* - Algorithmes et programmes : Preuve de terminaison d'une fonction récursive (variant entier positif strictement décroissant). Preuve de correction partielle et totale par récurrence sur les appels récursifs.


* **Concepts fondamentaux et pile d'exécution :**
    * Expliquer le principe d'une fonction récursive (condition d'arrêt / cas de base, appel récursif) et le fonctionnement de la pile d'exécution (empilement des cadres d'activation lors des appels successifs, dépilement au retour).
    * Définir la récursivité croisée (mutuelle). Expliquer sa mise en œuvre en langage C (nécessité de déclarer au préalable la signature de l'une des fonctions) et en OCaml (mot-clé `and`).
    * Tracer l'arbre des appels récursifs d'une fonction à appels multiples (ex. suite de Fibonacci ou coefficients du binôme $\binom{n}{k}$). Mettre en évidence le chevauchement d'appels (recalculs redondants entraînant une complexité exponentielle) et expliquer le principe de la mémoïsation.
* **Preuves de programmes récursifs  :**
    * Prouver la terminaison d'une fonction récursive en exhibant un variant strictement décroissant à valeurs entières positives.
    * Prouver la correction totale d'une fonction récursive par récurrence sur le paramètre d'appel (initialisation sur le cas de base, hérédité sur l'appel récursif).
* **Exemples traités :** Somme et maximum d'un tableau en version récursive. Algorithme d'Euclide, exponentiation rapide, recherche dichotomique, tours de Hanoï.

---

## Semaines du 23/11 et du 30/11

??? note "Chapitres concernés"
    * Les chapitres [C0](https://fabricenativel.github.io/cpge-info/mp2i/systemes/), [C1](https://fabricenativel.github.io/cpge-info/mp2i/introC/), [C2](https://fabricenativel.github.io/cpge-info/mp2i/discipline/), [C3](https://fabricenativel.github.io/cpge-info/mp2i/pointeurs/), [C4](https://fabricenativel.github.io/cpge-info/mp2i/arithmetique/) et [C5](https://fabricenativel.github.io/cpge-info/mp2i/recursivite/) des semaines précédentes
    * Le chapitre [**C6 - OCaml : aspects fonctionnels**](https://fabricenativel.github.io/cpge-info/mp2i/introOCaml/) :
        * [Cours](https://fabricenativel.github.io/cpge-info/mp2i/Cours/C6/C6-cours.pdf)
        * [TD](https://fabricenativel.github.io/cpge-info/mp2i/TD/TD6.pdf)
        * [TP](https://fabricenativel.github.io/cpge-info/mp2i/introOCaml/#travaux-pratiques)

??? rappel "Notions du [programme officiel](https://fabricenativel.github.io/cpge-info/officiel/programme.pdf) abordées"
    * *Section 3.1* - Types et abstraction : types prédéfinis, types composés, inférence pratique de types à la lecture d'un code, distinction entre structure de données mutable et immuable.
    * *Annexe B.1* - Langage OCaml (traits et éléments à connaître) :
        * Traits généraux : typage statique, inférence des types, polymorphisme, passage par valeur, portée lexicale, curryfication, fonctions d'ordre supérieur, gestion automatique de la mémoire.
        * Définitions et types de base : `let`, `let rec`, `let ... in`, `fun`, expression conditionnelle `if ... then ... else ...` ; types `int`, `float`, `bool` (évaluation paresseuse), `char`, `string` (immuabilité, `s.[i]`, `^`, `String.length`), `unit` (`()`, séquenceur `;`, affichages `print_*`), comparaisons (`=`, `<>`, `<`, `<=`, `>`, `>=`).
        * Types structurés et filtrage : $n$-uplets, listes (`'a list`, constructeurs `[]` et `::`, opérateur `@` et sa complexité, `List.length`), type `'a option`, déclarations de types (types sommes / unions, constructeurs commençant par une majuscule), filtrage par motif (`match ... with ...`, motif universel `_`, linéarité, exhaustivité et ordre des motifs).
    * *Annexe B.2* - Langage OCaml (éléments utilisables après rappel) : opérateur `**`, fonctions de conversion entre types de base, types enregistrements immuables, fonctions d'ordre supérieur du module `List` (`List.map`, `List.filter`, `List.fold_left`).


* **Paradigme fonctionnel, expressions et typage :**
    * Expliquer les caractéristiques d'OCaml : évaluation d'expressions (absence d'instructions), immuabilité, typage statique, inférence de types, polymorphisme (`'a`, `'b`) et ramasse-miettes (*garbage collector*).
    * Déterminer le type et la valeur d'une expression OCaml, ou identifier une erreur de typage (opérateurs entiers/flottants `+`/`+.`, `*`/`*.`, `**`, concaténation `^`, absence de conversion implicite, cohérence des types dans `if ... then ... else ...`, clause `else` omise uniquement pour le type `unit`, parenthésage des appels et des arguments négatifs).
    * Distinguer environnement global (`let`) et environnement local (`let ... in`).
* **Fonctions, curryfication et ordre supérieur :**
    * Écrire une fonction simple ou récursive (`let`, `let rec`).
    * Expliquer et utiliser la **curryfication**, l'**application partielle**, les **fonctions anonymes** (`fun x -> ...`) et les **fonctions d'ordre supérieur** (prenant une fonction en argument ou renvoyant une fonction).
* **Types construits et filtrage par motif :**
    * Définir et manipuler des $n$-uplets, des types enregistrements, des types sommes  et le type prédéfini `'a option` (`None` / `Some v`) pour sécuriser les fonctions partielles.
    * Écrire un filtrage par motif (`match ... with ...`) en respectant l'exhaustivité, la linéarité, l'ordre des motifs et l'usage du motif générique `_`.
* **Listes et récursion structurelle :**
    * Écrire des fonctions récursives par filtrage sur les listes : longueur, somme, appartenance, $n$-ième élément, recherche/suppression d'occurrences, partition suivant un prédicat.
    * Utiliser les fonctions d'ordre supérieur sur les listes (`List.map`, `List.filter`, `List.fold_left`) en les combinant avec des fonctions anonymes.
* **Exemples traités :** Fonctions numériques (exponentiation rapide, suite de Syracuse), types construits (cartes à jouer, figures géométriques, couleurs, rationnels, étudiants), dérivation numérique et dichotomie par ordre supérieur, manipulations récursives de listes.

---

## Semaines du 07/12 et du 14/12

??? note "Chapitres concernés"
    * Les chapitres [C0](https://fabricenativel.github.io/cpge-info/mp2i/systemes/), [C1](https://fabricenativel.github.io/cpge-info/mp2i/introC/), [C2](https://fabricenativel.github.io/cpge-info/mp2i/discipline/), [C3](https://fabricenativel.github.io/cpge-info/mp2i/pointeurs/), [C4](https://fabricenativel.github.io/cpge-info/mp2i/arithmetique/), [C5](https://fabricenativel.github.io/cpge-info/mp2i/recursivite/) et [C6](https://fabricenativel.github.io/cpge-info/mp2i/introOCaml/) des semaines précédentes
    * Le chapitre [**C8 - Structures de données séquentielles**](https://fabricenativel.github.io/cpge-info/mp2i/sl/) :
        * [Cours](https://fabricenativel.github.io/cpge-info/mp2i/Cours/C8/C8-cours.pdf)
        * [TD](https://fabricenativel.github.io/cpge-info/mp2i/TD/TD8.pdf)
        * [TP](https://fabricenativel.github.io/cpge-info/mp2i/sl/#travaux-pratiques)

??? rappel "Notions du [programme officiel](https://fabricenativel.github.io/cpge-info/officiel/programme.pdf) abordées"
    * *Section 3.1* - Types et abstraction : définition d'une structure de données abstraite comme un type muni d'opérations (constructeur, accesseur, transformateur). Distinction entre interface (type abstrait de données) et implémentation concrète (interchangeabilité, modularité). Distinction entre structure de données mutable et immuable.
    * *Section 3.2* - Structures de données séquentielles :
        * Structure de liste : implémentation par un tableau (statique ou redimensionnable/dynamique) et par des maillons chaînés (listes simplement ou doublement chaînées).
        * Structure de pile (LIFO) et structure de file (FIFO) : interfaces usuelles, implémentation par un tableau (tableau borné, tableau circulaire) ou par des maillons chaînés.
        * Comparaison du coût des opérations selon le choix de l'implémentation.
    * *Section 1.1* - Algorithmes et programmes : analyse de la complexité, notion de coût amorti sur des exemples simples.
    * *Annexe B.1* et *Annexe B.2* - Langage OCaml : listes immuables (`'a list`, complexité de `::` et `@`, fonctions du module `List`), piles et files immuables, et interface des modules mutables `Stack` et `Queue` (`create`, `is_empty`, `push`, `pop`, exception `Empty`).


* **Interface, implémentation et tableaux :**
    * Distinguer clairement l'**interface** (type abstrait de données : constructeurs, accesseurs, transformateurs et leurs complexités) de l'**implémentation**, ainsi que les structures **mutables** et **immuables**.
    * Expliquer l'organisation contiguë en mémoire d'un tableau (accès en $\mathcal{O}(1)$ par calcul d'adresse, insertion/suppression en $\mathcal{O}(n)$) et le principe des **tableaux dynamiques** (redimensionnement par doublement de la capacité conduisant à un ajout en fin en $\mathcal{O}(1)$ amorti).
    * Comparer les complexités des opérations usuelles (accès au $i$-ième élément, recherche, ajout/suppression en tête et en fin) entre tableau statique, tableau dynamique, liste simplement chaînée et liste doublement chaînée (*deque*).
* **Listes chaînées (C et OCaml) :**
    * Implémenter et manipuler des listes simplement chaînées en langage C (`struct` maillon, pointeur `NULL`, création, affichage, ajout/suppression en tête en $\mathcal{O}(1)$, parcours, libération mémoire sans fuite ni déréférencement après `free`, variantes avec maillon fantôme ou liste doublement chaînée).
    * Manipuler les listes immuables en OCaml (`'a list` ou type somme récursif), connaître la complexité des opérateurs `::` ($\mathcal{O}(1)$) et `@` ($\mathcal{O}(n_1)$) ainsi que des fonctions usuelles du module `List` (`mem`, `length`, `map`, `for_all`, `exists`, `rev`, `filter`, `iter`, `fold_left`, `fold_right`).
* **Piles et files (interfaces et implémentations) :**
    * Connaître la sémantique et l'interface usuelle d'une **pile** (LIFO : `est_vide`, `empiler`, `depiler`) et d'une **file** (FIFO : `est_vide`, `enfiler`, `defiler`), et savoir programmer des opérations en respectant strictement l'interface.
    * Implémenter une pile en C par liste chaînée (tête = sommet) ou par tableau de capacité bornée (avec indice/taille courante `t`), et en OCaml de façon immuable avec `'a list` (`depiler` renvoyant le couple `(sommet, nouvelle_pile)`).
    * Implémenter une file en C par liste chaînée avec deux pointeurs (`tete` pour défiler et `queue` pour enfiler en $\mathcal{O}(1)$, en gérant les cas limites de la file vide ou à un élément) ou par **tableau circulaire** (*ring buffer* avec indice `d` et taille `t`), et en OCaml de façon immuable à l'aide de **deux piles** (pile d'entrée et pile de sortie).
    * Connaître l'interface des modules `Stack` et `Queue` de la bibliothèque standard d'OCaml (`create`, `is_empty`, `push`, `pop`).
* **Complexité amortie : (à partir du 14/12)** 
    * Expliquer la notion de coût amorti et utiliser la **méthode du potentiel** ($\widehat{c_i} = c_i + \Phi(S_i) - \Phi(S_{i-1})$) sur les exemples classiques du cours et du TD : pile avec `multipop`, file implémentée par deux piles, redimensionnement par doublement d'un tableau dynamique (`append`), compteur binaire.
* **Exemples traités :** Inversion au sommet d'une pile, calcul de la taille d'une file via son interface, pile avec accès au minimum en $\mathcal{O}(1)$, chasse aux bugs mémoire et renversement en place d'une liste chaînée en C, tableaux dynamiques (`list`/`vector` en C), file de priorité par liste triée, expressions bien parenthésées, évaluation en notation polonaise inverse (NPI), problème de Josèphe.

