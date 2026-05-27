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
    def __init__(self):
        self.tab = []
        self.heap_size = 0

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

def main():

    kol = Queue()

    priorytety = [7, 5, 1, 2, 5, 3, 4, 8, 9]
    dane = "GRYMOTYLA"
    elementy = []
    for idx in range(len(priorytety)):
        elementy.append(Element(dane[idx], priorytety[idx]))
    for elem in elementy:
        kol.enqueue(elem)

    kol.print_tree(0,0)
    kol.print_tab()

    first = kol.dequeue()
    print(kol.peek())
    kol.print_tab()
    print(first)

    while True:
        dq = kol.dequeue()
        if dq is None:
            break
    
    kol.print_tab()

if __name__ == "__main__":
    main()