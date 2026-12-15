#include <assert.h>
#include <stdbool.h>
#include <stdio.h>

struct couple_s
{
    int fst;
    int snd;
};
typedef struct couple_s couple;

couple deux_somme_naif(int t[], int n, int s)
{
    couple res = {.fst = -1, .snd = -1};
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < n; j++)
        {
            if ((i != j) && (t[i] + t[j] == s))
            {
                res.fst = i;
                res.snd = j;
                return res;
            }
        }
    }
    return res;
}

void deux_somme_naif_ptr(int t[], int n, int s, int *pi, int *pj)
{
    for (int i = 0; i <= n - 2; i++)
    {
        for (int j = i + 1; j < n; j++)
        {
            if (t[i] + t[j] == s)
            {
                *pi = i;
                *pj = j;
                return;
            }
        }
    }
    *pi = -1;
    *pj = -1;
}

int recherche_dicho(int t[], int d, int f, int x)
{
    if (f < d)
    {
        return -1;
    }
    int m = (f + d) / 2;
    if (t[m] == x)
    {
        return m;
    }
    if (t[m] < x)
    {
        return recherche_dicho(t, m + 1, f, x);
    }
    return recherche_dicho(t, d, m - 1, x);
}

couple deux_somme_dicho(int t[], int n, int s)
{
    couple res = {.fst = -1, .snd = -1};
    for (int i = 0; i <= n - 2; i++)
    {
        int j = recherche_dicho(t, i + 1, n - 1, s - t[i]);
        if (j != -1)
        {
            res.fst = i;
            res.snd = j;
            return res;
        }
    }
    return res;
}

couple deux_somme_opt(int t[], int n, int s)
{
    couple res = {.fst = -1, .snd = -1};
    int g = 0;
    int d = n - 1;
    while (g < d)
    {
        int somme = t[g] + t[d];
        if (somme == s)
        {
            res.fst = g;
            res.snd = d;
            return res;
        }
        else if (somme < s)
        {
            g++;
        }
        else
        {
            d--;
        }
    }
    return res;
}

int main(void)
{
    int t[] = {-5, -1, 2, 4, 7, 11, 15};
    int n = 7;

    couple c = deux_somme_naif(t, n, 9);
    assert(c.fst == 2 && c.snd == 4 && t[c.fst] + t[c.snd] == 9);
    c = deux_somme_naif(t, n, 26); // utilise le dernier élément t[6] = 15
    assert(c.fst == 5 && c.snd == 6);
    c = deux_somme_naif(t, n, 12);
    assert(c.fst < 0 && c.snd < 0);
    c = deux_somme_naif(t, n, 8); // 4 + 4 interdit (indices distincts)
    assert(c.fst < 0 && c.snd < 0);
    c = deux_somme_naif(t, 1, 0);
    assert(c.fst < 0 && c.snd < 0);
    c = deux_somme_naif(t, 0, 0);
    assert(c.fst < 0 && c.snd < 0);

    int i = 0, j = 0;
    deux_somme_naif_ptr(t, n, 26, &i, &j);
    assert(i == 5 && j == 6);
    deux_somme_naif_ptr(t, n, 12, &i, &j);
    assert(i == -1 && j == -1);

    assert(recherche_dicho(t, 0, n - 1, -5) == 0);
    assert(recherche_dicho(t, 0, n - 1, 15) == 6);
    assert(recherche_dicho(t, 0, n - 1, 0) == -1);

    c = deux_somme_dicho(t, n, 9);
    assert(c.fst == 2 && c.snd == 4);
    c = deux_somme_dicho(t, n, 26);
    assert(c.fst == 5 && c.snd == 6);
    c = deux_somme_dicho(t, n, 12);
    assert(c.fst == -1 && c.snd == -1);
    c = deux_somme_dicho(t, n, 8);
    assert(c.fst == -1 && c.snd == -1);

    c = deux_somme_opt(t, n, 9);
    assert(c.fst == 2 && c.snd == 4);
    c = deux_somme_opt(t, n, 26);
    assert(c.fst == 5 && c.snd == 6);
    c = deux_somme_opt(t, n, 12);
    assert(c.fst == -1 && c.snd == -1);
    c = deux_somme_opt(t, n, -6);
    assert(c.fst == 0 && c.snd == 1);
    c = deux_somme_opt(t, 1, 0);
    assert(c.fst == -1 && c.snd == -1);

    // Exemple de l'introduction
    int ex[] = {-5, -3, 1, 5, 7, 8};
    c = deux_somme_opt(ex, 6, 2);
    assert(c.fst != c.snd && ex[c.fst] + ex[c.snd] == 2);
    c = deux_somme_opt(ex, 6, 1);
    assert(c.fst == -1 && c.snd == -1);

    printf("All C tests passed!\n");
    return 0;
}
