from __future__ import annotations

global SIZE
SIZE = 6

class ListElement:
    def __init__(self, next_element: ListElement, *args, **kwargs):
        self.__list = [None for i in range(SIZE)]
        # self.write_ind = 0
        # self.read_ind = 0
        self.elem_amount = 0
        self.next_element = next_element
        # self.size = len(self.__list)

    def add(self, value, index: int):
        self.__list[index] = value

    def remove(self, index):
        self.__list[index] = None

class UnrolledLinkedList:
    def __init__(self, *args, **kwargs):
        self.__list = [None for i in range(SIZE)]

    def get(self, index: int):
        pass

    def insert(self, value, list_index: int):
        pass

    def delete(self, list_index: int):
        pass

    def state(self):
        pass