hide: - navigation  in index.md

{{dm(3,"Synthèse du semestre 1")}}

!!! note
    * Lorsqu'aucune indication n'est donnée sur le langage à utiliser, vous pouvez librement coder en C ou en OCaml (et idéalement traiter l'exercice avec les deux).
    * Les exercices sont (approximativement) de difficulté croissante.
    * Le dernier exercice (première partie d'un sujet zéro de concours) est à traiter en dernier.

## Exercice 1 : Nombres abondants

On dit qu'un entier $n > 0$ est *abondant* lorsqu'il est strictement inférieur à la somme de ses diviseurs stricts positifs (c'est-à-dire strictement inférieurs à $n$). Par exemple :

 * Les diviseurs stricts de $20$ sont $1, 2, 4, 5$ et $10$, de somme $23$, donc $20$ est abondant.
 * Les diviseurs stricts de $32$ sont $1, 2, 4, 8$ et $16$, de somme $31$, donc $32$ n'est pas abondant.
 * Les diviseurs stricts de $28$ sont $1, 2, 4, 7$ et $14$, de somme $28$, donc $28$ n'est pas abondant ($28$ est dit *parfait*).

Combien y a-t-il de nombres abondants strictement inférieurs à $100\,000$ ?

Vérifiez votre réponse : {{check_reponse("24794")}}


## Exercice 2 : Changements de base et récursivité

1. Effectuer « à la main » (en détaillant la méthode utilisée) les conversions suivantes :
    * convertir $(213)_{10}$ en base $2$ et en base $16$ ;
    * convertir $(10110110)_2$ en base $10$ et en base $16$ ;
    * convertir $(\text{2B7})_{16}$ en base $2$ et en base $10$.

2. On souhaite convertir un entier naturel $n \geqslant 0$ depuis la base $10$ vers une base quelconque $b$ ($2 \leqslant b \leqslant 36$). Pour les bases supérieures à $10$, on représente les chiffres de $10$ à $35$ par les lettres majuscules `'A'` à `'Z'` (on pourra utiliser la chaîne `"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"`).

    Écrire une fonction *récursive* prenant en arguments un entier naturel $n$ et une base $b$, qui affiche ou renvoie (sous forme de chaîne de caractères) l'écriture de $n$ en base $b$ (on veillera à traiter correctement le cas $n = 0$).

    À l'aide de votre programme, déterminer l'écriture en base $36$ de l'entier $40\,884\,429$.

    Vérifiez votre réponse : {{check_reponse("OCAML")}}

3. Inversement, écrire une fonction *récursive* prenant en entrée l'écriture d'un entier naturel en base $b$ ($2 \leqslant b \leqslant 36$, sous forme de chaîne de caractères) ainsi que la base $b$, et renvoyant sa valeur en base $10$.

    ??? Aide "Indication"
        Pour éviter de recalculer explicitement les puissances de $b$, on pourra exploiter le schéma de Horner : si un entier $n$ s'écrit $c_k c_{k-1} \dots c_1 c_0$ en base $b$, alors :

        $$
        n = b \times (c_k c_{k-1} \dots c_1)_b + c_0.
        $$

    À l'aide de votre programme, déterminer la valeur en base $10$ du nombre $(\text{BASE10})_{36}$.

    Vérifiez votre réponse : {{check_reponse("683248644")}}


## Exercice 3 : Pile

1. Résoudre [l'exercice du mot mystère du chapitre 8](https://fabricenativel.github.io/cpge-info/mp2i/sl/#exercice-12-mot-mystere) en utilisant OCaml.

    Vérifiez votre réponse : {{ check_reponse("CONCOURS")}}

2. Même question en langage C.

??? Aide "Indication"
    On pourra utiliser une pile qu'on implémentera par la méthode de son choix.

## Exercice 4 : Comptine enfantine

Certaines comptines enfantines ont pour objectif de désigner une personne « au hasard » ; un exemple bien connu est *Am, stram, gram, pic et pic et colégram*. On suppose que $N$ enfants numérotés de $0$ à $N-1$ sont assis en cercle et que l'un d'entre eux (le numéro $k$) récite une comptine contenant $S$ syllabes. À la première syllabe, il désigne son suivant immédiat dans le cercle, puis il avance d'un enfant à chaque syllabe jusqu'à la fin de la comptine. L'enfant désigné à la fin de la comptine doit quitter le cercle et son suivant immédiat devient le nouveau récitant (qui désigne donc à son tour son propre suivant à la première syllabe), et ainsi de suite jusqu'à ce qu'un seul enfant reste.

1. Donner une illustration de ce processus avec $N=5$ et $S=7$, en supposant que l'enfant $0$ commence.

2. Implémenter en OCaml un programme exécutant ce processus et donnant le numéro de l'enfant restant. On pourra utiliser le module `Queue` d'OCaml, dont on rappelle ci-dessous les fonctions principales :

    * `#!ocaml Queue.create : unit -> 'a Queue.t` qui crée une file vide d'éléments de type `'a` ;
    * `#!ocaml Queue.push : 'a -> 'a Queue.t -> unit` (ou `#!ocaml Queue.add`) qui enfile un élément ;
    * `#!ocaml Queue.pop : 'a Queue.t -> 'a` (ou `#!ocaml Queue.take`) qui défile un élément.

3. Dans un cercle de $1000$ enfants avec une comptine de $4200$ syllabes, quel sera le dernier enfant restant (on rappelle que le premier enfant porte le numéro $0$ et qu'il récite en premier la comptine) ? {{check_reponse("94")}}

4. Reprendre cet exercice en C en implémentant la file par la méthode de votre choix.


## Exercice 5 : Terminaison d'une fonction

Montrer la terminaison de la fonction ci-dessous pour tout $n \in \mathbb{N}^*$ :

```ocaml
--8<-- "DM3/term.ml"
```

## Exercice 6 : Problème du drapeau hollandais

On dispose d'un tableau `#!ocaml t : int array` de longueur $n$ dont tous les éléments appartiennent à $\{0, 1, 2\}$. On souhaite trier `t` *en place*, en un seul parcours ($\mathcal{O}(n)$) et en espace auxiliaire $\mathcal{O}(1)$, afin que tous les $0$ apparaissent en premier, suivis des $1$, puis des $2$.

Pour cela, on maintient trois indices entiers $b$, $i$ et $r$ (implémentés en OCaml par trois références `b`, `i` et `r`, initialisées respectivement à $0$, $0$ et $n - 1$), de sorte que l'invariant de boucle $\mathcal{I}$ suivant soit vérifié avant chaque itération de la boucle `#!ocaml while !i <= !r` :

!!! note "Invariant de boucle $\mathcal{I}$"
    * $0 \leqslant b \leqslant i \leqslant r + 1 \leqslant n$ ;
    * le contenu du tableau `t` est une permutation de son contenu initial ;
    * pour tout entier $k$ tel que $0 \leqslant k < b$, `t.(k) = 0` ;
    * pour tout entier $k$ tel que $b \leqslant k < i$, `t.(k) = 1` ;
    * pour tout entier $k$ tel que $i \leqslant k \leqslant r$, l'élément `t.(k)` n'a pas encore été examiné ;
    * pour tout entier $k$ tel que $r < k < n$, `t.(k) = 2`.

1. Préciser les opérations à effectuer dans chacun des trois cas possibles pour `t.(!i)` ($0$, $1$ ou $2$) afin de préserver l'invariant $\mathcal{I}$. Expliquer en particulier pourquoi on n'incrémente *pas* `i` lorsque `t.(!i) = 2`.

2. Dérouler l'algorithme à la main sur le tableau `#!ocaml [|2; 0; 1; 2; 1; 0|]` en indiquant les valeurs de $b$, $i$, $r$ et le contenu du tableau après chaque itération.

3. Écrire en OCaml une fonction `#!ocaml drapeau_hollandais : int array -> unit` mettant en œuvre cet algorithme (on pourra définir au préalable une fonction auxiliaire `#!ocaml echange : 'a array -> int -> int -> unit`).

4. Prouver la *terminaison* de l'algorithme (en exhibant un variant de boucle), sa *correction* (en vérifiant que l'invariant $\mathcal{I}$ est initialisé, conservé à chaque itération et implique la postcondition en sortie de boucle), puis déterminer sa *complexité temporelle*.

## Exercice 7 : Tas de sable abélien


On considère une grille carrée de dimension $n \times n$ dont chaque case contient un nombre entier positif ou nul de grains de sable. On fait évoluer cette grille de la façon suivante afin de simuler l'effondrement d'un tas de sable :

* tant qu'il existe au moins une case contenant un tas *instable*, c'est-à-dire contenant *au moins $4$ grains*, un éboulement se produit sur cette case : elle perd $4$ grains et cède $1$ grain à chacun de ses $4$ voisins orthogonaux (haut, bas, gauche, droite) ;
* si un voisin se situe hors des limites de la grille, le grain correspondant sort de la grille et est définitivement perdu.

Le processus s'arrête lorsque toutes les cases de la grille contiennent au plus $3$ grains (état stable). Une propriété remarquable de ce modèle est que *l'état stable final* ne dépend pas de l'ordre dans lequel on traite les cases instables ; pour cette raison, ce modèle de tas de sable est dit *abélien*.

On a illustré ci-dessous l'évolution d'un tas de $16$ grains posé initialement sur la case centrale d'une grille de dimension $3 \times 3$ jusqu'à sa stabilisation (les cases instables, contenant au moins $4$ grains, sont mises en évidence en gras) :
![evolution sable](./ex_sable.png){.imgcentre width=800}

On dépose $10\,000$ grains de sable sur la case centrale d'une grille initialement vide de dimension $51 \times 51$. Une fois le tas stabilisé, combien de cases contiennent exactement $3$ grains de sable ?

Vérifiez votre réponse : {{check_reponse("1164")}}

## Exercice 8 : Ensembles d'entiers

Première partie du sujet zéro de {{sc("ccmp")}} à télécharger ci-dessous :

{{telecharger("Exercice 1","./ExtraitS0_MPI.pdf")}}