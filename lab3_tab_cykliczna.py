class CyclicTable:
    def __init__(self, *args, **kwargs):
        self.__list = [None for i in range(5)]
        self.write_ind = 0
        self.read_ind = 0
        self.size = len(self.__list)

    def is_empty(self):
        return self.write_ind == self.read_ind

    def peek(self):
        return self.__list[self.read_ind]

    def dequeue(self):
        if self.is_empty():
            return None

        start_data = self.peek()
        self.__list[self.read_ind] = None
        self.read_ind += 1
        if self.read_ind == self.size:      # wrap-around
            self.read_ind = 0
        
        return start_data

    def enqueue(self, data):
        self.__list[self.write_ind] = data
        self.write_ind += 1
        if self.write_ind == self.size:     # wrap-around
            self.write_ind = 0
    
        if self.write_ind == self.read_ind:
            new_alloc = [None for i in range(2 * self.size)]
            new_alloc[:self.read_ind] = self.__list[:self.read_ind]
            new_alloc[-(self.size-self.read_ind):] = self.__list[self.read_ind:]

            self.read_ind += self.size
            self.__list = new_alloc
            self.size = len(self.__list)
            

    def state(self) -> str:
        str_list = [str(elem) for elem in self.__list]
        str_list = "[" + " ".join(str_list) + "]"
        return str_list
        
    def __str__(self) -> str:
        if self.is_empty():
            return "[]"
        else:
            str_list = []
            for ind in range(self.read_ind, self.size):
                if self.__list[ind] is None:
                    continue
                str_list.append(str(self.__list[ind]))
            for ind in range(0, self.read_ind):
                if self.__list[ind] is None:
                    continue
                str_list.append(str(self.__list[ind]))
            str_list = "[" + " ".join(str_list) + "]"
            return str_list

        
def main():

    tablica = CyclicTable()
    for x in range(1,5):
        tablica.enqueue(x)
    print(tablica.dequeue())
    print(tablica.peek())
    print(tablica)
    for x in range(5,9):
        tablica.enqueue(x)
    print(tablica.state())

    while tablica.is_empty() == False:
        elem = tablica.dequeue()
        print(elem)
    
    print(tablica)

if __name__ == "__main__":
    main()
