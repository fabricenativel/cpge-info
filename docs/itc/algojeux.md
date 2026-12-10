{% set num = 21 %}
{% set niveau = "itc_s3"%}

{{ titre_chapitre(num,niveau)}}

## Cours

{{ affiche_cours(num) }}

## Travaux pratique

{{exo("Représentation par liste d'adjacence",[],0)}}

On rappelle qu'un graphe peut-être représenté par liste d'adjacence et qu'en Python, on peut utiliser un dictionnaire dont les clés sont les noeuds du graphe et les valeurs  la liste des successeurs de la clé. Par exemple, le graphe 
<div class="centre">
    ```mermaid
    graph LR
    A(("A"))
    B(("B"))
    C(("C"))
    D(("D"))
    E(("E"))
    A --> B
    A --> C
    C --> E
    D --> E
    B --> C
    C --> D
    ```
    </div>

est représenté par le dictionnaire 

```python
ex_graphe = {
    'A' : [B,C],
    'C' : [E,D],
    'D' : [E],
    'B' : [C],
    'E' : [],
}
```

1. Ecrire en Python une fonction `ajoute_arc` qui prend en argument un dictionnaire représentant un graphe par liste d'adjacence ainsi que deux sommets et ajoute cet arc dans le dictionnaire.

    !!! aide
        Penser à prévoir le cas où les sommets n'existent pas encore dans le dictionnaire.

2. Utiliser cette fonction pour en partant d'un dictionnaire vide, construire le dictionnaire représentant le graphe ci-dessus

3. Le module `graphviz` de Python permet de visualiser un graphe, ajouter l'instruction permettant d'importer de module au début de votre programme.

4. Aucune connaissance sur l'utilisation de ce module n'est attendue aussi on fournit ci-dessous une fonction `visualise` permettant  de visualiser un graphe représenté par liste d'adjacence à l'aide d'un dictionnaire. Recopier cette fonction et l'utiliser afin de visualiser le graphe construit ci-dessus.
```python
def visualise(graphe):
        img_graphe = graphviz.Digraph()
        for s in graphe:
             img_graphe.node(s)
             for t in graphe[s]:
                  img_graphe.edge(s,t)
        img_graphe.view()
```

5. Ecrire une fonction `ajoute` qui crée un sommet dans le graphe. Si ce sommet existe déjà, la fonction ne fait rien.

6. Ecrire une fonction `supprimer` qui supprime un sommet ainsi que tous les arcs (entrant ou sortant) de ce sommet. Si ce sommet n'existe pas, la fonction ne fait rien.

6. Ecrire une fonction `supprime` qui permet d'enlever un arc dans le graphe (si l'arc n'existe pas la fonction ne fait rien)

7. Tester vos fonctions en construisant et en visualisant le graphe de votre choix.

{{exo("Représentation par matrice d'adjacence",[])}}

On rappelle qu'un graphe peut-être représenté par une matrice d'adjacence $M$, si $M_{ij}=1$ alors il y a un arc allant sur sommet $i$ au sommet $j$. En Python, on utilisera une liste de liste afin de représenté la matrice et pour simplifier, les noms des sommets seront leur index dans la liste.Par exemple, le graphe 
<div class="centre">
    ```mermaid
    graph LR
    A(("A"))
    B(("B"))
    C(("C"))
    D(("D"))
    E(("E"))
    A --> B
    A --> C
    C --> E
    D --> E
    B --> C
    C --> D
    ```
    </div>

est représenté par la liste de liste  :

```python
ex_graphe = [
    [0,1,1,0,1],
    [0,0,1,0,0],
    [0,0,0,1,1],
    [0,0,0,0,1],
    [0,0,0,0,0]
]
```
Le graphe vide  est représenté par la liste vide.

1. Ecrire une fonction `ajoute_sommet` qui prend en argument un graphe représentée par une liste de liste et ajoute un nouveau sommet.

    !!! aide
        Il faut donc ajouter une nouvelle liste et un 0 à la fin de toutes les lignes.

2. Ecrire une fonction `ajoute_arc` qui prend en argument l'indice de deux sommets et ajoute l'arc correspondant.

    !!! aide
        Penser à utiliser la fonction précédente pour ajouter des sommets si l'indice des sommets à ajouter dépasse la taille du graphe

3. Utiliser la fonction précédente afin de construire le graphe donnée en exemple ci-dessus en partant du graphe vide (qui est représenté par `[]`)

4. Comme dans l'exercice précédent, visualiser votre graphe à l'aide de la fonction fournie ci-dessous (ne pas oublier d'importer le module `graphviz`). On rappelle que les sommets sont ici nommés avec leur indice dans la matrice, donc $0, 1, \dots$

```python
def visualise(graphe):
     img_graphe = graphviz.Digraph()
     n = len(graphe)
     for s in range(n):
          img_graphe.node(str(s))
     for s in range(n):
          for t in range(n):
               if graphe[s][t]==1:
                    img_graphe.edge(str(s),str(t))
     img_graphe.view()
```

{{exo("Parcours en profondeur",[])}}

<div class="centre">
```mermaid
graph LR
A(("A"))
B(("B"))
C(("C"))
D(("D"))
E(("E"))
F(("F"))
G(("G"))
H(("H"))
A --> B
A --> C
C --> F
C --> G
E --> G
G --> F
B --> E
C --> H
B --> D
D --> C
E --> D
```
</div>

1. Visualisation d'un parcours *depth first search*  
Un [outil en ligne](https://visualgo.net/en/dfsbfs){target=_blank}, permet de visualiser le résultat du parcours en profondeur d'un graphe. Utiliser cet outil pour construire le graphe ci-dessus puis l'utiliser pour visualiser le parcours en profondeur.

    !!! attention
        Dans le menu bien choisir: **DFS**

2. Rappeler le principe de l'algorithme de parcours en profondeur (voir le cours ou le code en pseudo-langage donné dans l'outil de visualisation)

3. Ecrire cet algorithme en Python en utilisant la représentation du graphe sous forme d'une liste d'adjacence.

4. Tester votre implémentation en comparant avec les résultats obtenus sur l'outil de visualisation


{{exo("File et module deque",[])}}

On rappelle qu'une file est une structure de données de type {{sc("fifo")}} (premier entré, premier sorti). Les opérations de base (enfiler ou défiler) doivent s'effectuer de façon efficace (c'est-à-dire en $O(1)$)

1. Si on considère qu'une liste de Python est une file (la sortie de la file est à la fin), quelle opération permet d'enfiler ? de défiler ?

2. Ecrire les opérations `enfiler` et `defiler` sur une liste de Python.

3. Vérifier expérimentalement que `defiler` ne s'effectue pas en temps constant.

    !!! aide
        On peut mesurer le temps d'execution d'une opération à l'aide de la fonction `perf_counter` du module `time`

4. Le module `deque` (accessible avec `from collections import deque`) permet en Python une implémentation efficace des files. Les opérations de base sont données ci-dessous :
```python
ma_file = deque() #création d'une file vide
ma_file.appendleft(42) #On enfile 42
res = ma_file.pop() #on défile 42 (dans res)
```
Utiliser cette nouvelle implémentation et vérifier expérimentalement que les opérations s'effectuent bien en $O(1)$.

{{exo("Parcours en largeur",[])}}

<div class="centre">
```mermaid
graph LR
A(("A"))
B(("B"))
C(("C"))
D(("D"))
E(("E"))
F(("F"))
G(("G"))
H(("H"))
A --> B
A --> C
C --> F
C --> G
E --> G
G --> F
B --> E
C --> H
B --> D
D --> C
E --> D
```
</div>

1. Visualisation d'un parcours *breadth first search*  
Un [outil en ligne](https://visualgo.net/en/dfsbfs){target=_blank}, permet de visualiser le résultat du parcours en largeur d'un graphe. Utiliser cet outil pour construire le graphe ci-dessus puis l'utiliser pour visualiser le parcours en largeur.

    !!! attention
        Dans le menu bien choisir: **BFS**

2. Rappeler le principe de l'algorithme de parcours en largeur (voir le cours ou le code en pseudo-langage donné dans l'outil de visualisation)

3. Ecrire cet algorithme en Python en utilisant la représentation du graphe sous forme d'une liste d'adjacence.

    !!! aide
        On pourra utiliser le module `deque` pour gérer la file contenant les sommets à traiter mais aussi une simple liste (étant donné la taille du graphe, les considérations de performance sont sans importance)

4. Tester votre implémentation en comparant avec les résultats obtenus sur l'outil de visualisation

{{ exo("Distances et plus courts chemins par parcours en largeur",[])}}

On rappelle que dans un graphe non pondéré, le **parcours en largeur** (BFS) explore les sommets par « cercles concentriques » autour du sommet de départ : d'abord les sommets à distance $1$, puis ceux à distance $2$, etc. Il permet donc de déterminer directement la **distance minimale** (en nombre d'arêtes) entre le sommet de départ et tous les sommets accessibles, ainsi qu'un **plus court chemin**.

On représente ici un graphe en Python par un dictionnaire de listes d'adjacence (comme aux exercices 1 et 5) : chaque sommet est une clé associée à la liste de ses voisins.

1. **Lecture du graphe depuis un fichier texte**  
    Télécharger le fichier ci-dessous, qui décrit un graphe **non orienté** à $50$ sommets et $100$ arêtes. Chaque ligne contient deux entiers `u v` représentant une arête entre le sommet `u` et le sommet `v`.

    {{telecharger("Graphe exemple (50 sommets et 100 arêtes)","./files/C21/ex50.txt")}}

    !!! attention
        Dans ce fichier, les sommets sont numérotés de `1` à `50` (et non à partir de `0`). Comme on utilise un dictionnaire, cela ne pose aucune difficulté particulière.

    Écrire une fonction Python `lire_graphe(nom_fichier)` qui lit le fichier et renvoie le dictionnaire d'adjacence correspondant.

    !!! aide
        * On peut initialiser un dictionnaire vide `graphe = {}` (ou `{i: [] for i in range(1, 51)}`).
        * Pour chaque ligne du fichier, on récupère les deux entiers grâce à :
          ```python
          u, v = [int(x) for x in ligne.split()]
          ```
        * Le graphe étant **non orienté**, chaque arête `u v` doit être ajoutée dans les **deux sens** : `v` dans `graphe[u]` et `u` dans `graphe[v]`.
        * *Vérification rapide :* après chargement, `len(graphe)` doit valoir `50` et les voisins du sommet `42` (triés) doivent être `[10, 19, 25, 29, 34, 38]`.

2. **Calcul des distances minimales**  
    En reprenant le parcours en largeur de l'exercice précédent (avec `deque` du module `collections`), écrire une fonction `distances_bfs(graphe, depart)` qui renvoie un dictionnaire `dist` associant à chaque sommet accessible depuis `depart` sa distance minimale en nombre d'arêtes.

    !!! aide
        * Le dictionnaire `dist` sert **à la fois** à mémoriser les distances et à savoir si un sommet a déjà été visité (`if v not in dist:`).
        * Initialiser `dist = {depart: 0}` et la file `file = deque([depart])`.
        * Tant que la file n'est pas vide :
            1. défiler un sommet `s` (`s = file.pop()` si on enfile avec `file.appendleft(...)`, ou `s = file.popleft()` si on enfile avec `file.append(...)`) ;
            2. pour chaque voisin `v` de `s` dans `graphe[s]` : si `v not in dist`, poser `dist[v] = dist[s] + 1` et enfiler `v`.

3. **Application sur le graphe `ex50.txt`**  
    Lancer `distances_bfs` sur le graphe lu précédemment en partant du sommet `42`. Un seul sommet se situe à la distance maximale du sommet `42`.

    !!! aide
        La distance maximale s'obtient avec `d_max = max(dist.values())`. Il suffit ensuite de parcourir `dist` pour repérer le sommet `s` tel que `dist[s] == d_max`.

    Multiplier le numéro de ce sommet par cette distance maximale et vérifier votre résultat : {{check_reponse("200")}}

4. **Mémoriser les prédécesseurs**  
    Pour le moment, la fonction `distances_bfs` donne la longueur d'un plus court chemin mais pas le chemin lui-même.  
    Écrire une fonction `bfs_parents(graphe, depart)` qui reprend l'algorithme précédent en maintenant un dictionnaire `parent` indiquant, pour chaque sommet découvert, le sommet d'où l'on vient :

    * au départ : `parent = {depart: None}` ;
    * à chaque fois qu'un voisin `v` est découvert depuis `s` (`v not in dist`) : `parent[v] = s`.

    La fonction renverra le couple `(dist, parent)`.

5. **Reconstruire un plus court chemin**  
    Écrire une fonction `reconstruire_chemin(parent, arrivee)` qui renvoie la liste des sommets composant le plus court chemin de `depart` jusqu'à `arrivee` (ou `None` si `arrivee` n'est pas accessible).

    !!! aide
        * Si `arrivee not in parent`, renvoyer `None`.
        * Sinon, partir de `sommet = arrivee` et construire la liste en remontant les parents :
          ```python
          chemin = []
          sommet = arrivee
          while sommet is not None:
              chemin.append(sommet)
              sommet = parent[sommet]
          chemin.reverse()
          return chemin
          ```

    Un seul chemin de longueur minimale ($4$ arêtes) permet de relier le sommet `42` au sommet `43` dans `ex50.txt`. Quel est ce chemin ?  
    Vérifier votre résultat en entrant les sommets séparés par des points-virgules (en incluant `42` au début et `43` à la fin) : {{check_reponse("42;29;9;49;43")}}

{{ exo("Résolution de labyrinthe par un parcours en largeur",[])}}

On considère un labyrinthe rectangulaire fourni sous la forme d'un fichier texte {{sc("ascii")}} où les caractères `.` indiquent les cases libres et les caractères `@` indiquent les murs infranchissables. Une case est repérée par le couple `(l, c)` (*numéro de ligne*, puis *numéro de colonne*), la case en haut à gauche ayant pour coordonnées `(0, 0)`.

Dans l'exemple $10 \times 10$ ci-dessous, la case de départ `D` a pour coordonnées `(6, 4)` et la case d'arrivée `A` a pour coordonnées `(1, 6)` :

```
@@@@@@@@@@
@....@A@.@
@.@@.@...@
@.@@.@@.@@
@.@...@..@
@......@.@
@@@@D....@
@..@...@.@
@.....@@.@
@@@@@@@@@@
```

Les seuls déplacements autorisés sont **haut, bas, gauche et droite** (pas de diagonale). Le but de l'exercice est de déterminer le nombre minimal de déplacements pour aller de `D` à `A` (ou `-1` s'il n'existe aucun chemin). Dans l'exemple ci-dessus, la distance minimale est **11** (un chemin optimal est fléché ci-dessous) :

```
@@@@@@@@@@
@....@A@.@
@.@@.@^<.@
@.@@.@@^@@
@.@...@^<@
@......@^@
@@@@x>>>^@
@..@...@.@
@.....@@.@
@@@@@@@@@@
```

On peut modéliser ce labyrinthe comme un graphe dont les **sommets** sont les cases libres `(l, c)` et où deux cases adjacentes sont reliées par une arête. Un **parcours en largeur** depuis `D` explore alors le labyrinthe vague par vague : d'abord les cases accessibles en $1$ déplacement (marquées `1`), puis celles accessibles en $2$ déplacements (marquées `2`), et ainsi de suite :

```
@@@@@@@@@@          @@@@@@@@@@
@....@A@.@          @....@A@.@
@.@@.@...@          @.@@.@...@
@.@@.@@.@@          @.@@.@@.@@
@.@...@..@   --->   @.@.2.@..@
@...1..@.@          @..212.@.@
@@@@D1...@          @@@@D12..@
@..@1..@.@          @..@12.@.@
@.....@@.@          @...2.@@.@
@@@@@@@@@@          @@@@@@@@@@
```

Les fichiers décrivant un labyrinthe suivent tous le même format :

* 1re ligne : la hauteur `h` (nombre de lignes) ;
* 2e ligne : la largeur `w` (nombre de colonnes) ;
* 3e ligne : les coordonnées `dl dc` de la case de départ ;
* 4e ligne : les coordonnées `al ac` de la case d'arrivée ;
* les `h` lignes suivantes : la grille du labyrinthe composée de `.` et de `@`.

Vous pouvez télécharger ci-dessous le petit labyrinthe de l'exemple ainsi qu'un grand labyrinthe ($512 \times 512$, extrait du [2D Pathfinding Benchmark](https://www.movingai.com/benchmarks/grids.html){target=_blank}) :

{{telecharger("Petit labyrinthe (10x10)","./files/C21/minilaby.txt")}}

{{telecharger("Grand labyrinthe (512x512)","./files/C21/labyrinthe.txt")}}

1. **Lecture du fichier de labyrinthe**  
    Écrire une fonction `lire_labyrinthe(nom_fichier)` qui lit un fichier au format ci-dessus et renvoie un 5-uplet `(h, w, depart, arrivee, grille)` où :
    * `h` et `w` sont des entiers ;
    * `depart` et `arrivee` sont des couples d'entiers `(ligne, colonne)` ;
    * `grille` est la liste des `h` chaînes de caractères représentant les lignes du labyrinthe (sans le caractère `'\n'`).

    !!! aide
        ```python
        def lire_labyrinthe(nom_fichier):
            with open(nom_fichier, "r") as f:
                lignes = [ligne.strip() for ligne in f.readlines()]
            h = int(lignes[0])
            w = int(lignes[1])
            dl, dc = [int(x) for x in lignes[2].split()]
            al, ac = [int(x) for x in lignes[3].split()]
            grille = lignes[4:]
            return h, w, (dl, dc), (al, ac), grille
        ```
        Tester sur `minilaby.txt` : on doit obtenir `h = 10`, `w = 10`, `depart = (6, 4)`, `arrivee = (1, 6)` et `grille[6][4] == '.'`.

2. **Trouver les cases voisines accessibles**  
    Écrire une fonction `voisins(grille, h, w, l, c)` qui renvoie la liste des couples `(nl, nc)` des cases adjacentes à `(l, c)` (haut, bas, gauche, droite) qui se trouvent à l'intérieur de la grille **et** ne sont pas des murs (`'.'`).

    !!! aide
        On peut parcourir les $4$ déplacements `[(-1, 0), (1, 0), (0, -1), (0, 1)]` : pour chaque `(dl, dc)`, poser `nl = l + dl` et `nc = c + dc`, puis vérifier `0 <= nl < h and 0 <= nc < w and grille[nl][nc] == '.'`.  
        *Vérification sur `minilaby.txt` :* `voisins(grille, h, w, 6, 4)` doit renvoyer les $3$ cases `(5, 4)`, `(7, 4)` et `(6, 5)`.

3. **Résolution par parcours en largeur**  
    Il est inutile de construire explicitement un dictionnaire pour tout le graphe : la fonction `voisins` suffit à connaître les voisins de n'importe quelle case `(l, c)`.  
    Écrire une fonction `resoudre_labyrinthe(nom_fichier)` qui effectue un parcours en largeur depuis `depart` (avec `deque`) et renvoie la longueur du plus court chemin jusqu'à `arrivee`, ou `-1` si aucun chemin n'existe.

    !!! aide
        * Comme un couple `(l, c)` est immuable en Python, on peut directement l'utiliser comme **clé** d'un dictionnaire `dist` :
            * initialiser `dist = {depart: 0}` et `file = deque([depart])` ;
            * tant que `file` n'est pas vide : défiler une case `(l, c)` ; si `(l, c) == arrivee`, renvoyer `dist[(l, c)]` ;
            * pour chaque case voisine `v` dans `voisins(grille, h, w, l, c)` : si `v not in dist`, poser `dist[v] = dist[(l, c)] + 1` et enfiler `v` ;
            * si la file se vide sans avoir atteint `arrivee`, renvoyer `-1`.
        * Sur le grand labyrinthe ($512 \times 512$), l'utilisation de `deque` (au lieu d'une liste avec `pop(0)`) est indispensable pour que le calcul reste rapide (moins d'une seconde).

4. **Tests et validation**
    * Tester `resoudre_labyrinthe("minilaby.txt")` : la fonction doit renvoyer **11**.
    * Tester `resoudre_labyrinthe("labyrinthe.txt")` et vérifier votre réponse : {{check_reponse("4847")}}

5. ***(Pour aller plus loin)*** **Reconstruire et afficher le chemin**  
    En ajoutant un dictionnaire `parent` (exactement comme dans l'exercice précédent, avec `parent = {depart: None}`), écrire une fonction `chemin_labyrinthe(nom_fichier)` qui renvoie la liste des coordonnées `(l, c)` du plus court chemin de `depart` à `arrivee`.  
    Tester sur `minilaby.txt` et afficher le labyrinthe dans la console en remplaçant les cases du chemin par le caractère `'*'`.


