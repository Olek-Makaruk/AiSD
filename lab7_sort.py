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
    
class Queue:
    def __init__(self, tab = None):
        if tab is None:
            self.tab = []
            self.heap_size = 0
        else:
            self.heap_size = len(tab)
            self.tab = tab

            idx = self.parent(self.heap_size - 1)
            while idx >= 0:
                self.repair_heap(idx)
                idx -= 1

    def is_empty(self):
        return self.heap_size == 0

    def peek(self):
        if self.is_empty():
            return None
        else:
            return self.tab[0]

    def dequeue(self):
        if self.is_empty():
            return None
        
        old_root = self.tab[0]
        
        self.tab[0], self.tab[self.heap_size - 1] = self.tab[self.heap_size - 1], self.tab[0]

        self.heap_size -= 1

        self.repair_heap(0)

        return old_root
    
    def repair_heap(self, idx):
        while True:
            largest = idx
            
            if self.left(idx) < self.heap_size and self.tab[self.left(idx)] > self.tab[largest]:
                largest = self.left(idx)
                
            if self.right(idx) < self.heap_size and self.tab[self.right(idx)] > self.tab[largest]:
                largest = self.right(idx)
                
            if largest != idx:
                self.tab[idx], self.tab[largest] = self.tab[largest], self.tab[idx]
                idx = largest
            else:
                break

    def enqueue(self, elem):
        if self.heap_size == len(self.tab):
            self.tab.append(elem)
        elif self.heap_size < len(self.tab):
            self.tab[self.heap_size] = elem
            
        self.heap_size += 1

        idx = self.heap_size - 1
        while idx > 0 and self.tab[idx] > self.tab[self.parent(idx)]:
            self.tab[idx], self.tab[self.parent(idx)] = self.tab[self.parent(idx)], self.tab[idx]
            idx = self.parent(idx)
        
    def left(self, idx):
        return 2*(idx+1)-1

    def right(self, idx):
        return 2*(idx+1)

    def parent(self, idx):
        return (idx-1) // 2

    def print_tab(self):
        print ('{', end=' ')
        print(*self.tab[:self.heap_size], sep=', ', end = ' ')
        print( '}')

    def print_tree(self, idx, lvl):
        if idx<self.heap_size:           
            self.print_tree(self.right(idx), lvl+1)
            print(2*lvl*'  ', self.tab[idx] if self.tab[idx] else None)           
            self.print_tree(self.left(idx), lvl+1)

def swapsort(tab: list) -> list:
    for idx in range(len(tab)):
        min_val = min(tab[idx:])
        min_idx = tab.index(min_val, idx)
        tab[idx], tab[min_idx] = tab[min_idx], tab[idx]
    return tab


def shiftsort(tab: list) -> list:
    for idx in range(len(tab)):
        min_val = min(tab[idx:])
        min_idx = tab.index(min_val, idx)
        
        min_val = tab.pop(min_idx)
        tab.insert(idx, min_val)
    return tab

def main():

    which_test = int(input("Podaj numer testu: "))

    if which_test == 1:
        # TEST 1
        # 1.
        tab = [Element(value, key) for key,value in  [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]]
        q = Queue(tab)

        print("przed sortem:")
        q.print_tab()
        q.print_tree(0, 0)

        while not q.is_empty():
            print(q.dequeue())

        print("po sorcie:")
        print(tab)

        print("NIESTABILNE")

        # 2.
        tab = [Element(value, key) for key,value in  [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]]
        print(swapsort(tab))
        print("NIESTABILNE")

        tab = [Element(value, key) for key,value in  [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]]
        print(shiftsort(tab))
        print("NIESTABILNE")

    elif which_test == 2:
        # TEST 2
        # metoda kopcowa
        tab = []
        for _ in range(10000):
            tab.append(int(random.random() * 100))

        t_start = time.perf_counter()

        q = Queue(tab)
        while not q.is_empty():
            print(q.dequeue())

        t_stop = time.perf_counter()

        print("Czas obliczeń (rozebranie kopca):", "{:.7f}".format(t_stop - t_start))

        # swap
        tab = []
        for _ in range(10000):
            tab.append(int(random.random() * 100))

        t_start = time.perf_counter()

        swapsort(tab)

        t_stop = time.perf_counter()

        print("Czas obliczeń (wybieranie przez swap):", "{:.7f}".format(t_stop - t_start))

        # swap
        tab = []
        for _ in range(10000):
            tab.append(int(random.random() * 100))

        t_start = time.perf_counter()

        shiftsort(tab)

        t_stop = time.perf_counter()

        print("Czas obliczeń (wybieranie przez shift):", "{:.7f}".format(t_stop - t_start))
    else:
        raise ValueError("Zły numer testu")
    

if __name__ == "__main__":
    main()