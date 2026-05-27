import random

class Node:
    def __init__(self, key, value, levels: int, *args, **kwargs):
        self.key = key
        self.value = value
        self.levels = levels
        self.tab = [None for _ in range(levels)]

class SkipList:
    def __init__(self, max_level, *args, **kwargs):
        self.max_level = max_level
        self.head = Node(None, None, max_level)

    def randomLevel(self, p=0.5):
        lvl = 1   
        while random.random() < p and lvl < self.max_level:
            lvl = lvl + 1
        return lvl

    def search(self, key):
        current = self.head
        for i in range(self.max_level - 1, -1, -1):
            while current.tab[i] is not None and current.tab[i].key < key:
                current = current.tab[i]
        
        current = current.tab[0]
        
        if current is not None and current.key == key:
            return current.value
        return None

    def insert(self, key, value):
        update = [self.head] * self.max_level
        current = self.head
        
        for i in range(self.max_level - 1, -1, -1):
            while current.tab[i] is not None and current.tab[i].key < key:
                current = current.tab[i]
            update[i] = current
            
        current = current.tab[0]
        
        if current is not None and current.key == key:
            current.value = value
        else:
            lvl = self.randomLevel()
            new_node = Node(key, value, lvl)
            
            for i in range(lvl):
                new_node.tab[i] = update[i].tab[i]
                update[i].tab[i] = new_node

    def remove(self, key):
        update = [None] * self.max_level
        current = self.head

        for i in range(self.max_level - 1, -1, -1):
            while current.tab[i] is not None and current.tab[i].key < key:
                current = current.tab[i]
            update[i] = current
            
        current = current.tab[0]

        if current is not None and current.key == key:
            for i in range(self.max_level):
                if update[i].tab[i] != current:
                    break
                update[i].tab[i] = current.tab[i]

    def __str__(self):
        result = []
        current = self.head.tab[0]
        while current is not None:
            result.append(f"({current.key}:{current.value})")
            current = current.tab[0]
        return "[" + ", ".join(result) + "]"

    def displayList_(self):
        node = self.head.tab[0]  # pierwszy element na poziomie 0
        keys = []                # lista kluczy na tym poziomie
        
        while node is not None:
            keys.append(node.key)
            node = node.tab[0]

        for lvl in range(self.max_level - 1, -1, -1):
            print(f"{lvl}  ", end=" ")
            node = self.head.tab[lvl]
            idx = 0
            while node is not None:
                while node.key > keys[idx]:
                    print(end=5*" ")
                    idx += 1
                idx += 1
                print(f"{node.key:2d}:{node.value:2s}", end="")
                node = node.tab[lvl]
            print()

def main():
    random.seed(42)
    lista = SkipList(5)
    litery = "ABCDEHIJKLMNO"

    for indeks, litera in enumerate(litery):
        lista.insert(indeks + 1, litera)
    print(lista)
    print(lista.search(2))
    print(lista.insert(2, 'Z'))
    print(lista.search(2))
    for x in range(5, 8):
        lista.remove(x)
    print(lista.displayList_())
    lista.insert(6, 'W')
    print(lista.displayList_())


if __name__ == "__main__":
    main()