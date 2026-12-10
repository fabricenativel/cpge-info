import hanoi

def resoudre(n, dep, arr, sup):
    if n==1:
        hanoi.deplace_disque(dep, arr)
    else:
        resoudre(n-1, dep, sup, arr)
        hanoi.deplace_disque(dep, arr)
        resoudre(n-1, sup, arr, dep)

n = 8
hanoi.dessine_depart(n)
resoudre(n, 1, 3, 2)
hanoi.fin()