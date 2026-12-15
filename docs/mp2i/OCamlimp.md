{% set num = 9 %}
{% set niveau = "mp2i_s1"%}

{{ titre_chapitre(num,niveau)}}

{{ citation("OCaml offers a happy compromise here, making it easy and natural to program in a pure style, but also providing great support for imperative programming","realworldocaml.org","[Real World OCaml](https://dev.realworldocaml.org/index.html)")}}

## Cours

{{ affiche_cours(num) }}

## Travaux dirigés

{{ td(num) }}


## Travaux pratiques

{{ exo("Manipulation des références",[],0)}}

1. Écrire une fonction `#!ocaml affiche : int ref -> unit` qui permet d'afficher l'entier dont une référence est passée en argument.

2. Écrire une fonction `echange` qui échange le contenu de deux références (sur des objets de même type) données en argument.

3. Créer une fonction `#!ocaml incremente : int ref -> unit` qui ajoute $1$ à la valeur contenue dans la référence entière donnée en argument.

{{ exo("Manipulation d'enregistrement modifiable",[]) }}

Dans toute la suite, on manipule le type suivant :
```ocaml
type fraction = {mutable numerateur : int; mutable denominateur : int}
```

!!! aide
    On rappelle qu'on peut créer un objet de type `fraction` avec :
    ```ocaml
    let ma_fraction = {numerateur = 45; denominateur = 12}
    ```

1. Écrire une fonction `afficher` permettant d'afficher un objet de type `fraction`.

2. Rappeler rapidement le principe de l'algorithme d'Euclide permettant de calculer le {{sc("pgcd")}} de deux entiers, puis en écrire une implémentation récursive en OCaml.

3. Écrire une fonction `#!ocaml simplifie : fraction -> unit` qui prend en argument une fraction et ne renvoie rien mais modifie la fraction fournie en argument de façon à la rendre irréductible.

4. Tester votre fonction sur la fraction `ma_fraction` donnée ci-dessus.

{{ exo("Création de tableaux",[]) }}

Les fonctions ci-dessous pourront être utiles pour tester les fonctions des autres exercices :

1. Une fonction `cree_tableau` qui prend en argument trois entiers `taille`, `vmin` et `vmax`, et crée un tableau de taille `taille` contenant des entiers au hasard compris entre `vmin` et `vmax` (inclus).

    !!! aide
        On rappelle que `Random.int` prend en argument un entier `n` et tire au hasard un entier compris entre `0` **inclus** et `n` **exclu**.

2. Une fonction `affiche_tableau` qui prend en argument un tableau d'entiers et affiche les éléments de ce tableau.

{{ exo("Rechercher un élément",[]) }}

On veut écrire la fonction `#!ocaml appartient : 'a -> 'a array -> bool` qui renvoie `true` ou `false` suivant que l'élément se trouve ou non dans le tableau. Par exemple, `#!ocaml appartient 2 [|6; 7; 9; 12|]` s'évalue à `false`.

1. Proposer une solution utilisant une boucle `for`. Peut-on quitter la boucle dès que l'élément est rencontré (à la façon de ce qu'on a pu faire en C) ? Pourquoi ?

2. Proposer une solution utilisant une boucle `while`. Cette fois, est-il possible de quitter la boucle dès qu'on rencontre l'élément ?

3. Proposer une version récursive n'utilisant pas de boucle.

4. À l'aide de l'exception prédéfinie `Exit` et d'un bloc `#!ocaml try ... with`, reprendre la version avec boucle `for` de la question 1 afin de quitter immédiatement la boucle dès que l'élément est trouvé.



{{ exo("Algorithmes classiques (pour réviser)",[]) }}

1. Écrire en OCaml une fonction permettant de trier un tableau d'éléments par la méthode de votre choix. On rappelle qu'il faut connaître (et avoir déjà implémenté au moins une fois) :

    * le tri par insertion ;
    * le tri par sélection ;
    * le tri à bulles ;
    * le tri fusion.

2. Implémenter l'algorithme de recherche dichotomique en OCaml.

{{ exo("Crible d'Ératosthène",[]) }}

On rappelle qu'un nombre premier est un entier naturel ayant exactement deux diviseurs : $1$ et lui-même ; ainsi, $13$ est premier mais pas $15$. Le [crible d'Ératosthène](https://fr.wikipedia.org/wiki/Crible_d%27%C3%89ratosth%C3%A8ne) est un algorithme permettant de trouver tous les nombres premiers inférieurs ou égaux à un entier `n` donné.

!!! abstract "Algorithme"
    * on crée un tableau de booléens `premiers` de taille `n + 1` ;
    * on initialise le tableau à `true` sauf `premiers.(0)` et `premiers.(1)` qui sont à `false` puisque $0$ et $1$ ne sont pas premiers ;
    * on parcourt ce tableau à partir de `i = 2` : si `premiers.(i)` vaut `true`, alors on met tous ses multiples (sauf lui-même) à `false` ;
    * le parcours s'arrête dès que l'entier `i` est strictement supérieur à $\sqrt{n}$.

1. Écrire une fonction `crible` qui prend en paramètre un entier `n` et implémente cet algorithme de façon à renvoyer le tableau de booléens issu du crible (c'est-à-dire tel que `tab.(i)` contient `true` si `i` est premier et `false` sinon).

2. Écrire une fonction `premiers` qui prend en argument un entier `n`, utilise la fonction précédente puis crée la liste des nombres premiers jusqu'à `n`.

3. Écrire une fonction `somme_premiers` qui prend en argument un entier `seuil` et renvoie la somme de tous les nombres premiers inférieurs ou égaux à `seuil`. Par exemple `somme_premiers 100` renvoie `1060`.

4. Utiliser votre fonction pour calculer la somme des nombres premiers jusqu'à $100\,000$. Testez votre réponse dans le formulaire suivant : {{check_reponse("454396537")}}

{{ exo("Matrices et jeu de la vie de Conway",[]) }}

Le [jeu de la vie](https://fr.wikipedia.org/wiki/Jeu_de_la_vie) est un automate cellulaire imaginé par John Conway en 1970. Il se déroule sur une grille rectangulaire de dimensions $n \times p$, représentée en OCaml par une matrice de booléens de type `#!ocaml bool array array` où `true` représente une cellule *vivante* et `false` une cellule *morte*.

!!! abstract "Règles d'évolution"
    Chaque cellule possède jusqu'à $8$ voisins (orthogonaux et diagonaux) ; les cases situées hors des limites de la grille sont considérées comme mortes. À chaque génération, toutes les cellules évoluent *simultanément* selon les règles suivantes :

    * une cellule vivante reste vivante si elle possède exactement $2$ ou $3$ voisins vivants, et meurt sinon (par isolement ou surpopulation) ;
    * une cellule morte naît (devient vivante) si elle possède exactement $3$ voisins vivants, et reste morte sinon.

1. *Piège de l'aliasing :* dans l'interpréteur OCaml, exécuter `#!ocaml let g = Array.make 5 (Array.make 5 false);;` puis `#!ocaml g.(0).(1) <- true;;`. Observer le contenu de `g`, expliquer ce qui s'est produit et indiquer comment créer correctement une grille $n \times p$ initialisée à `false` avec `Array.make_matrix`.

2. Écrire une fonction `#!ocaml affiche_grille : bool array array -> unit` qui affiche la grille dans le terminal (par exemple `#` pour une cellule vivante et `.` pour une cellule morte).

3. Écrire une fonction `#!ocaml nb_voisins : bool array array -> int -> int -> int` telle que `nb_voisins g i j` renvoie le nombre de voisins vivants de la case `(i, j)` dans la grille `g`.

4. Écrire une fonction `#!ocaml etape : bool array array -> bool array array` qui calcule et renvoie la grille obtenue à la génération suivante. Expliquer pourquoi on crée une nouvelle matrice au lieu de modifier `g` directement en place.

5. Tester vos fonctions sur deux motifs classiques :
    * le *clignotant* (trois cellules vivantes alignées horizontalement), qui doit osciller avec une période $2$ ;
    * le *planeur* (*glider*), composé des $5$ cellules `(0, 1)`, `(1, 2)`, `(2, 0)`, `(2, 1)` et `(2, 2)`, qui se translate en diagonale toutes les $4$ générations.

6. On considère une grille $51 \times 51$ initialement vide dans laquelle on place au centre le motif du *R-pentomino*, en activant les $5$ cellules `(24, 25)`, `(24, 26)`, `(25, 24)`, `(25, 25)` et `(26, 25)`. Combien de cellules vivantes la grille contient-elle après $50$ générations ?

    Testez votre réponse : {{check_reponse("64")}}

## Humour d'informaticien

![semicolon](./Images/C9/semicolon.png){.imgcentre width=500px}