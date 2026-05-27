class Pair:
    def __init__(self, key, val):
        self.key = key
        self.val = val

TOMBSTONE = object()

class MixingTable:
    def __init__(self, size: int, c1: int = 1, c2: int = 0, *args, **kwargs):
        self.tab = [None for i in range(size)]
        self.size = size
        self.c1 = c1
        self.c2 = c2

    def h(self, key: int | str):
        if isinstance(key, str):
            char_sum = 0
            for char in key:
                char_sum += ord(char)
            key = char_sum
        return key % self.size

    def check_collision(self, key):
        start_index = self.h(key)
        if self.tab[start_index] is None:
            return start_index
        elif self.tab[start_index].key == key:
            return start_index
        else:
            new_index = start_index
            i = 0
            while self.tab[new_index] is not None:

                if self.tab[new_index] == TOMBSTONE:
                    return new_index
                
                i += 1

                if i >= self.size:
                    raise ValueError()
                new_index = (start_index + self.c1 * i + self.c2 * i**2) % self.size

            return new_index

    def search(self, key):
        start_index = self.h(key)
        i = 0

        while i < self.size:
            current_index = (start_index + self.c1 * i + self.c2 * i**2) % self.size
            
            if self.tab[current_index] is None:
                return None
            
            if self.tab[current_index] == TOMBSTONE:
                i += 1
                continue
                
            if self.tab[current_index].key == key:
                return self.tab[current_index].val
                
            i += 1

        # if self.tab[start_index] is None:
        #     return None
        # elif self.tab[start_index].key == key:
        #     return self.tab[start_index].val
        # else:
        #     new_index = start_index
        #     i = 0
        #     while self.tab[new_index] is not None:
        #         i += 1
        #         if i >= self.size:
        #             return None
        #         new_index = (start_index + self.c1 * i + self.c2 * i**2) % self.size

        #         if self.tab[new_index] is None:
        #             return None
                    
        #         if self.tab[new_index].key == key:
        #             return self.tab[new_index].val

    def insert(self, key: int | str, value):
        try:
            index = self.check_collision(key)
        except ValueError:
            print("Brak miejsca")
            return None
        
        self.tab[index] = Pair(key, value)

        # try:
        #     for pair in self.tab:
        #         if pair is None:
        #             continue
        #         elif pair.key == key:
        #             pair.val = value
        #             return
        #     index = self.check_collision(key)
        # except ValueError:
        #     print("Brak miejsca")       # TODO: check if correct
        # else:
        #     self.tab[index] = Pair(key, value)

    def remove(self, key):
        try:
            index = self.check_collision(key)
        except ValueError:
            print("Brak danej")
            return None
                    
        self.tab[index] = TOMBSTONE

    def __str__(self):
        str_dict = "{\n"
        for elem in self.tab:
            if elem is None:
                # str_dict += "None\n"
                continue
            elif elem is TOMBSTONE:
                # str_dict += "TOMBSTONE\n"
                continue
            else:
                str_dict += f"{elem.key}: {elem.val}\n"
        return str_dict + "}"


def main():

    def test_func_1(size, c1, c2):
        tablica = MixingTable(size, c1, c2)

        litery_1 = "ABCDE"
        litery_2 = "HIJKLMNO"
        for indeks, litera in enumerate(litery_1):
            tablica.insert(indeks + 1, litera)
        tablica.insert(18, "F")
        tablica.insert(31, "G")
        for indeks, litera in enumerate(litery_2):
            tablica.insert(indeks + 8, litera)

        print(tablica)

        print(tablica.search(5))
        print(tablica.search(14))
        tablica.insert(5, "Z")
        print(tablica.search(5))
        tablica.remove(5)
        print(tablica)
        print(tablica.search(31))
        
        tablica.insert('test', 'W')
        print(tablica)
    
    test_func_1(13, 1, 0)

    def test_func_2(size, c1, c2):
        tablica = MixingTable(size, c1, c2)

        litery = "ABCDEHIJKLMNO"
        for indeks, litera in enumerate(litery):
            tablica.insert((indeks + 1) * 13, litera)

        print(tablica)

    test_func_2(13, 1, 0)
    test_func_2(13, 0, 1)
    test_func_1(13, 0, 1)


if __name__ == "__main__":
    main()