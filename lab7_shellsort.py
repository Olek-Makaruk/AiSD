import random
import time

class Element:
    def __init__(self, dane, priorytet):
        self.__dane = dane
        self.__priorytet = priorytet

    def __lt__(self, other):
        return self.__priorytet < other.__priorytet

    def __gt__(self, other):
        return self.__priorytet > other.__priorytet
    
    def __repr__(self):
        return f"{self.__priorytet} : {self.__dane}"

def insertion_sort(tab: list) -> list:
    for i in range(1, len(tab)):
        key = tab[i]
        j = i - 1
        while j >= 0 and tab[j] > key:
            tab[j + 1] = tab[j]
            j -= 1
        tab[j + 1] = key

    return tab

def shellsort(tab: list) -> list:
    N = len(tab)
    h = 1

    while h < N/3:
        h = 3 * h + 1
    
    while h > 0:
        for i in range(h, N):
            
            j = i
            while j >= h and tab[j - h] > tab[j]:
                tab[j], tab[j - h] = tab[j - h], tab[j]
                j -= h

        h //= 3

    return tab

def main():
    which_test = int(input("Podaj numer testu: "))

    if which_test == 1:
        # TEST 1
        
        # insertion sort
        tab = [Element(value, key) for key,value in  [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]]
        print(f"Tablica przed sortowaniem: {tab}")

        t_start = time.perf_counter()
        ins_sort = insertion_sort(tab)
        t_stop = time.perf_counter()

        print(f"posortowane: {ins_sort}")
        print("Czas obliczeń (zwykle sortowanie przez wstawianie):", "{:.7f}".format(t_stop - t_start))
        print("STABILNE")
        print("\n")

        # shell sort
        tab = [Element(value, key) for key,value in  [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]]

        t_start = time.perf_counter()
        shl_sort = shellsort(tab)
        t_stop = time.perf_counter()

        print(f"posortowane: {shl_sort}")
        print("Czas obliczeń (metoda Shella):", "{:.7f}".format(t_stop - t_start))
        print("NIESTABILNE")

    elif which_test == 2:
        # TEST 2
        # insertion sort
        tab = []
        for _ in range(10000):
            tab.append(int(random.random() * 100))

        t_start = time.perf_counter()
        ins_sort = insertion_sort(tab)
        t_stop = time.perf_counter()

        print("Czas obliczeń (zwykle sortowanie przez wstawianie):", "{:.7f}".format(t_stop - t_start))

        # shell sort
        tab = []
        for _ in range(10000):
            tab.append(int(random.random() * 100))

        t_start = time.perf_counter()
        shl_sort = shellsort(tab)
        t_stop = time.perf_counter()

        print("Czas obliczeń (metoda Shella)):", "{:.7f}".format(t_stop - t_start))

    else:
        raise ValueError("Zły numer testu")

if __name__ == "__main__":
    main()