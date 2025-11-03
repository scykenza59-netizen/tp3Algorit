import random
import time

#  دالة لتوليد جدول كبير
def generer_tableau(taille, disposition="aleatoire"):
    if disposition == "croissant":
        return list(range(taille))
    elif disposition == "decroissant":
        return list(range(taille, 0, -1))
    else:  # aléatoire
        tab = list(range(taille))
        random.shuffle(tab)
        return tab


#  خوارزمية الترتيب بالاختيار
def tri_selection(tab):
    n = len(tab)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if tab[j] < tab[min_index]:
                min_index = j
        tab[i], tab[min_index] = tab[min_index], tab[i]


#  خوارزمية الترتيب بالفقاعات
def tri_bulles(tab):
    n = len(tab)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if tab[j] > tab[j + 1]:
                tab[j], tab[j + 1] = tab[j + 1], tab[j]


#  خوارزمية الترتيب بالإدراج
def tri_insertion(tab):
    n = len(tab)
    for i in range(1, n):
        cle = tab[i]
        j = i - 1
        while j >= 0 and tab[j] > cle:
            tab[j + 1] = tab[j]
            j -= 1
        tab[j + 1] = cle


#  دالة لقياس الزمن
def mesurer_temps(tri_fonction, tab):
    copie = tab.copy()
    debut = time.perf_counter_ns()  # دقة نانوثانية
    tri_fonction(copie)
    fin = time.perf_counter_ns()
    return (fin - debut) / 1_000_000  # بالمللي ثانية



tailles = [10_000, 50_000, 100_000]  # يمكنك رفعها
dispositions = ["aleatoire", "croissant", "decroissant"]
tris = [("Selection", tri_selection), ("Bulles", tri_bulles), ("Insertion", tri_insertion)]

for taille in tailles:
    for dispo in dispositions:
        print(f"\nTaille = {taille}, Disposition = {dispo}")
        tab = generer_tableau(taille, dispo)
        for nom, algo in tris:
            t = mesurer_temps(algo, tab)
            print(f"{nom:<10}: {t:.2f} ms")