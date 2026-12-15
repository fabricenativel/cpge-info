#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define SIZE 10000000

struct maillon_s
{
    int valeur;
    struct maillon_s *suivant;
};
typedef struct maillon_s maillon;
typedef maillon *liste;

void view_list(liste l)
{
    printf("-> ");
    while (l != NULL)
    {
        printf("%i -> ", l->valeur);
        l = l->suivant;
    }
    printf("null \n");
}

liste cree_liste()
{
    liste l = NULL;
    return l;
}

void ajout(liste *l, int v)
{
    liste nl = malloc(sizeof(maillon));
    nl->suivant = *l;
    nl->valeur = v;
    *l = nl;
}

void supprime(liste *l)
{
    if (l != NULL)
    {
        liste ls = (*l)->suivant;
        free(*l);
        *l = ls;
    }
}

void detruit(liste *l)
{
    liste oh;
    while (*l != NULL)
    {
        oh = *l;
        *l = (*l)->suivant;
        free(oh);
    }
}

int somme_liste(liste l)
{
    int s = 0;
    while (l != NULL)
    {
        s += l->valeur;
        l = l->suivant;
    }
    return s;
}

int somme_tab(int tab[], int size)
{
    int s = 0;
    for (int i = 0; i < size; i++)
    {
        s += tab[i];
    }
    return s;
}

void renverse(liste *l)
{
    if (*l != NULL && (*l)->suivant != NULL)
    {
        liste prec = NULL;
        liste courant = *l;
        liste suivant = (*l)->suivant;
        while (suivant != NULL)
        {
            courant->suivant = prec;
            prec = courant;
            courant = suivant;
            suivant = suivant->suivant;
        }
        courant->suivant = prec;
        *l = courant;
    }
}

int main()
{
    liste l = cree_liste();
    for (int i = 0; i < 5; i++)
    {
        ajout(&l, i);
    }
    view_list(l);
    renverse(&l);
    view_list(l);
    detruit(&l);
    return EXIT_SUCCESS;
}