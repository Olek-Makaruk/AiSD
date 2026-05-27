from __future__ import annotations
from enum import Enum, auto

class Side(Enum):
    LEFT = auto()
    RIGHT = auto()

class Node:
    def __init__(self, key, data, left: Node = None, right: Node = None, height: int = 0, *args, **kwargs):
        self.key = key
        self.data = data
        self.left = left
        self.right = right
        self.height = height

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

    def insert(self, key, data):
        self.root = self.__insert(self.root, key, data)

    def __insert(self, node, key, data):

        if not node:
            return Node(key, data, node_height=0)
        
        if key < node.key:
            node.left = self.__insert(node.left, key, data)
        elif key > node.key:
            node.right = self.__insert(node.right, key, data)
        else:
            node.data = data
            return node

        node.height = 1 + max(self.__get_height(node.left), self.__get_height(node.right))

        balance = self.__get_balance(node)

        # LL
        if balance > 1 and key < node.left.key:
            return self.rotate_right(node)

        # RR
        if balance < -1 and key > node.right.key:
            return self.rotate_left(node)

        # LR
        if balance > 1 and key > node.left.key:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        # RL
        if balance < -1 and key < node.right.key:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node
     
    def __get_min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def delete(self, key):
        self.root = self.__delete(self.root, key)

    def __delete(self, node, key):

        if not node:
            return node
        
        if key < node.key:
            node.left = self.__delete(node.left, key)
        elif key > node.key:
            node.right = self.__delete(node.right, key)
            
        else:
            if node.left is None:
                temp = node.right
                node = None
                return temp
            elif node.right is None:
                temp = node.left
                node = None
                return temp

            temp = self.__get_min_value_node(node.right)
            
            node.key = temp.key
            node.data = temp.data
            
            node.right = self.__delete(node.right, temp.key)

        if node is None:
            return node

        node.height = 1 + max(self.__get_height(node.left), self.__get_height(node.right))

        balance = self.__get_balance(node)

        # LL
        if balance > 1 and self.__get_balance(node.left) >= 0:
            return self.rotate_right(node)
        
        # LR
        if balance > 1 and self.__get_balance(node.left) < 0:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        # RR
        if balance < -1 and self.__get_balance(node.right) <= 0:
            return self.rotate_left(node)

        # RL
        if balance < -1 and self.__get_balance(node.right) > 0:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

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
    
    def __get_height(self, node):
        if not node:
            return -1
        return node.height
    
    def __get_balance(self, node):
        if not node:
            return 0
        return self.__get_height(node.left) - self.__get_height(node.right)
    
    def rotate_right(self, node):
        child = node.left
        T2 = child.right

        child.right = node
        node.left = T2

        # update heights
        node.height = 1 + max(self.__height(node.left), self.__height(node.right))
        child.height = 1 + max(self.__height(child.left), self.__height(child.right))

        return child

    def rotate_left(self, node):
        child = node.right
        T2 = child.left

        child.left = node
        node.right = T2

        # update heights
        node.height = 1 + max(self.__height(node.left), self.__height(node.right))
        child.height = 1 + max(self.__height(child.left), self.__height(child.right))

        return child


def main():
    drzewo = Tree()
    slownik = {50:'A', 15:'B', 62:'C', 5:'D', 2:'E', 1:'F', 11:'G', 100:'H', 7:'I', 6:'J', 55:'K', 52:'L', 51:'M', 57:'N', 8:'O', 9:'P', 10:'R', 99:'S', 12:'T'}
    for key, val in slownik.items():
        drzewo.insert(key, val)
    drzewo.print_tree()
    drzewo.print_as_list()
    print(drzewo.search(10))
    drzewo.delete(50)
    drzewo.delete(52)
    drzewo.delete(11)
    drzewo.delete(57)
    drzewo.delete(1)
    drzewo.delete(12)
    drzewo.insert(3, 'AA')
    drzewo.insert(4, 'BB')
    drzewo.delete(7)
    drzewo.delete(8)
    drzewo.print_tree()
    drzewo.print_as_list()

if __name__ == "__main__":
    main()