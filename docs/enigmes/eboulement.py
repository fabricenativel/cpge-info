VOISINS = [(1,0), (-1,0), (0,1), (0,-1)]

def in_grid(l, c, maxl, maxc):
    return 0<=l<maxl and 0<=c<maxc

def eboulement(grille, maxl, maxc):
    eboule = True
    while eboule:
        eboule = False
        for l,c in grille:
            if grille[(l,c)]>3:
                eboule = True
                nb = grille[(l,c)]//4
                grille[(l,c)] = grille[(l,c)]%4
                for dl, dc in VOISINS:
                    if in_grid(l+dl, c+dc, maxl, maxc):
                        grille[(l+dl,c+dc)] += nb

size = 51
grille={(i,j):0 for i in range(size) for j in range(size)}
grille[(size//2,size//2)]=10000
eboulement(grille,size,size)
nb = 0
for l,c in grille:
    if grille[(l,c)]==3:
        nb += 1
print(f"Réponse = {nb}")