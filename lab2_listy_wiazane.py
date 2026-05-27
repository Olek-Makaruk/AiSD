#skonczone
from __future__ import annotations

class Element:
    def __init__(self, data: tuple, next_element: Element | None = None, *args, **kwargs):
        self.data = data
        self.next = next_element

class LinkedList:
    def __init__(self, *args, **kwargs):
        self.head = None

    # transformatory
    def destroy(self):
        self.head = None

    def add(self, element: Element):
        element.next = self.head
        self.head = element
    
    def append(self, element: Element):
        if self.head is None:
            self.head = element
        else:
            check_last = self.head
            while (check_last.next != None):
                check_last = check_last.next
            check_last.next = element

    def remove(self):
        if self.head is None:
            raise ValueError("Pusta lista")
        else:
            self.head = self.head.next

    def remove_end(self):
        if self.head is None:
            raise ValueError("Pusta lista")
        elif self.head.next == None:
            self.head = None
        else:
            check_2nd_last = self.head
            while (check_2nd_last.next.next != None):
                check_2nd_last = check_2nd_last.next
            check_2nd_last.next = None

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
            raise ValueError("Pusta lista")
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
    print(uczelnie.length())
    uczelnie.remove()
    print(uczelnie.get())
    uczelnie.remove_end()
    print(uczelnie)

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