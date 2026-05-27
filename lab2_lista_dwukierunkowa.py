from __future__ import annotations

class Element:
    def __init__(self, data: tuple, next_element: Element | None = None, prev_element: Element | None = None, *args, **kwargs):
        self.data = data
        self.next = next_element
        self.prev = prev_element

class LinkedList:
    def __init__(self, *args, **kwargs):
        self.head = None
        self.tail = None

    # transformatory
    def destroy(self):
        """
        Usuwa całą listę.
        """
        current_elem = self.head
        while current_elem is not None:
            next_elem = current_elem.next

            current_elem.next = None
            current_elem.prev = None

            current_elem = next_elem

        self.head = None
        self.tail = None

    def add(self, element: Element):
        """
        Dodaje element na początek listy.
        """
        if self.head is None:
            self.head = element
            self.tail = element
        else:
            element.next = self.head
            element.prev = None
            self.head.prev = element
            self.head = element
    
    def append(self, element: Element): 
        """
        Dodaje element na koniec listy.
        """    
        if self.head is None:
            self.head = element
            self.tail = element
        else:
            self.tail.next = element
            element.prev = self.tail
            self.tail = element
            self.tail.next = None

    def remove(self):
        """
        Usuwa element z początku listy.
        """  
        if self.head is None:
            raise ValueError("Pusta lista")
        elif self.head.next is None:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

    def remove_end(self):
        """
        Usuwa element z końca listy.
        """ 
        if self.head is None:
            raise ValueError("Pusta lista")
        elif self.head.next is None:
            self.head = None
            self.tail = None
        else:
            self.tail.prev.next = None
            self.tail = self.tail.prev

    # obserwatory
    def is_empty(self) -> bool:
        if self.head is None:
            return True
        return False
        
    def length(self) -> int:
        if self.head is None:
            return 0
        else:
            list_length = 1
            check_last = self.head
            while (check_last.next != None):
                check_last = check_last.next
                list_length += 1

            return list_length
        
    def get(self) -> tuple:
        if self.head is None:
            return ValueError("Pusta lista")
        return self.head.data
    
    def __str__(self) -> str:
        if self.head is None:
            return ""
        else:
            str_list = "\n" + str(self.head.data) + "\n"
            element = self.head
            while (element.next != None):
                element = element.next
                str_list += str(element.data) + "\n"
            return str_list
        
    def print_backwards(self) -> str:
        if self.tail is None:
            return ""
        else:
            str_list = "\n" + str(self.tail.data) + "\n"
            element = self.tail
            while (element.prev != None):
                element = element.prev
                str_list += str(element.data) + "\n"
            return str_list
        


def main():

    lista_uczelni = [('AGH', 'Kraków', 1919),
    ('UJ', 'Kraków', 1364),
    ('PW', 'Warszawa', 1915),
    ('UW', 'Warszawa', 1915),
    ('UP', 'Poznań', 1919),
    ('PG', 'Gdańsk', 1945)]


    uczelnie = LinkedList()
    for i in range(3):
        uczelnie.append(Element(lista_uczelni[i]))

    for i in range(3, len(lista_uczelni)):
        uczelnie.add(Element(lista_uczelni[i]))

    print(uczelnie)
    print(uczelnie.print_backwards())
    print(uczelnie.length())
    uczelnie.remove()
    print(uczelnie.get())
    uczelnie.remove_end()
    print(uczelnie)
    print(uczelnie.print_backwards())
    uczelnie.destroy()
    print(uczelnie.is_empty())

    try:
        uczelnie.remove()
        uczelnie.remove_end()
    except ValueError:
        pass

    uczelnie.append(Element(lista_uczelni[0]))
    uczelnie.remove_end()
    print(uczelnie.is_empty())

    
if __name__ == "__main__":
    main()