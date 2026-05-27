from __future__ import annotations
from enum import Enum, auto

class Side(Enum):
    LEFT = auto()
    RIGHT = auto()

class Node:
    def __init__(self, key, data, left: Node = None, right: Node = None, *args, **kwargs):
        self.key = key
        self.data = data
        self.left = left
        self.right = right

class Tree:
    def __init__(self):
        self.root = None

    def search(self, key):
        try:
            return self.__search_node(key).data
        except ValueError:
            print("Błędny klucz")

    def __search_node(self, key):
        current_node = self.root
        if current_node == None:
            raise ValueError()
        while current_node != None:
            if key == current_node.key:
                return current_node
            elif key < current_node.key:
                current_node = current_node.left
            elif key > current_node.key:
                current_node = current_node.right

        if current_node == None:
            raise ValueError()
        
    def insert(self, key, data, current_node = None):
        if current_node == None:
            current_node = self.root
        if self.root == None:
            self.root = Node(key, data)
        else:
            if key < current_node.key:
                if current_node.left == None:
                    current_node.left = Node(key, data)
                else:
                    self.insert(key, data, current_node.left)
            elif key > current_node.key:
                if current_node.right == None:
                    current_node.right = Node(key,data)
                else:
                    self.insert(key, data, current_node.right)
            else:
                current_node.data = data
            

    def delete(self, key):
        parent = None
        node = None
        side = None

        current_node = self.root
        if current_node == None:
            raise ValueError()
        while current_node != None:
            if key == current_node.key:
                node = current_node
                break
            elif key < current_node.key:
                parent = current_node
                side = Side.LEFT
                current_node = current_node.left
            elif key > current_node.key:
                parent = current_node
                side = Side.RIGHT
                current_node = current_node.right

        if node == None:
            raise ValueError("Błędny klucz")

        # return parent.data, node.data, side
            
        if node.left == None and node.right == None:
            node = None
            if side == Side.RIGHT:
                parent.right = None
            elif side == Side.LEFT:
                parent.left = None
            else:
                raise ValueError()
            
        elif node.left != None and node.right != None:
            previous_node = node
            current_node = node.right

            while current_node.left != None:
                previous_node = current_node
                current_node = current_node.left

            node.key = current_node.key
            node.data = current_node.data

            if previous_node == node:
                previous_node.right = current_node.right
            else:
                previous_node.left = current_node.right

            # if current_node.right == None:
            #     current_node = None
            #     previous_node.left = None
            # elif current_node.right != None:
            #     previous_node.left = current_node.right
            #     current_node = None
            # else:
            #     raise ValueError()

        elif node.left != None:
            node = node.left
            if side == Side.RIGHT:
                parent.right = node
            elif side == Side.LEFT:
                parent.left = node
            else:
                raise ValueError()
        elif node.right != None:
            node = node.right
            if side == Side.RIGHT:
                parent.right = node
            elif side == Side.LEFT:
                parent.left = node
            else:
                raise ValueError()

    def __print_as_list(self, node):
        if node is not None:
            self.__print_as_list(node.left)

            print(f"{node.key} {node.data},", end="")

            self.__print_as_list(node.right)

    def print_as_list(self):
        self.__print_as_list(self.root)
        print()

    def print_tree(self):
        print("==============")
        self.__print_tree(self.root, 0)
        print("==============")

    def __print_tree(self, node, lvl):
        if node!=None:
            self.__print_tree(node.right, lvl+5)

            print()
            print(lvl*" ", node.key, node.data)
     
            self.__print_tree(node.left, lvl+5)

    def height(self):
        return self.__height(self.root)

    def __height(self, node):
        if node is None:
            return -1
        
        left_height = self.__height(node.left)
        
        right_height = self.__height(node.right)

        return 1 + max(left_height, right_height)


def main():
    drzewo = Tree()
    slownik = {50:'A', 15:'B', 62:'C', 5:'D', 20:'E', 58:'F', 91:'G', 3:'H', 8:'I', 37:'J', 60:'K', 24:'L'}
    for key, val in slownik.items():
        drzewo.insert(key, val)
    drzewo.print_tree()
    drzewo.print_as_list()
    print(drzewo.search(24))
    drzewo.insert(20, 'AA')
    drzewo.insert(6, 'M')
    drzewo.delete(62)
    drzewo.insert(59, 'N')
    drzewo.insert(100, 'P')
    drzewo.delete(8)
    drzewo.delete(15)
    drzewo.insert(55, 'R')
    drzewo.delete(50)
    drzewo.print_tree()
    drzewo.delete(5)
    drzewo.delete(24)
    print(drzewo.height())
    drzewo.print_as_list()
    drzewo.print_tree()
    
if __name__ == "__main__":
    main()