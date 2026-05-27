class Node:
    def __init__(self):
        self.keys = []
        self.children = [None]
        self.size = 0

class BTree:
    def __init__(self, max_size):
        self.root = None
        self.max_size = max_size

    def __helper(self, node, key, child = None):
        idx = 0
        while idx < node.size and node.keys[idx] < key:
            idx += 1

        node.keys.insert(idx, key)
        node.children.insert(idx + 1, child)
        node.size += 1

        if node.size < self.max_size:
            return None
        
        mid = self.max_size // 2
        mid_key = node.keys[mid]

        new_node = Node()
        new_node.keys = node.keys[mid + 1:]
        new_node.children = node.children[mid + 1:]
        new_node.size = len(new_node.keys)

        node.keys = node.keys[:mid]
        node.children = node.children[:mid + 1]
        node.size = len(node.keys)

        return mid_key, new_node

    def insert(self, key, node=None):
        if self.root is None:
            self.root = Node()
            self.__helper(self.root, key)
            return
        
        if node is None:
            node = self.root
        
        idx = 0
        while idx < node.size and node.keys[idx] < key:
            idx += 1

        if node.children[0] is None:
            result = self.__helper(node, key)
        else:
            result = self.insert(key, node.children[idx])

            if result is not None:
                mid_key, new_node = result
                self.__helper(node, mid_key, new_node)

        if node == self.root and result is not None:
            mid_key, new_child = result
            new_root = Node()
            new_root.keys = [mid_key]
            new_root.children = [self.root, new_child]
            new_root.size = 1
            self.root = new_root
            return

        return result


    def print_tree(self):
        print("==============")
        self._print_tree(self.root, 0)
        print("==============")

    def _print_tree(self, node, lvl):
        if node!=None:
            for i in range(node.size+1): 	                	
                self._print_tree(node.children[i], lvl+1)
                if i<node.size:
                    print(lvl*'  ', node.keys[i])

def main():
    tree1 = BTree(4)

    lista = [5, 17, 2, 14, 7, 4, 12, 1, 16, 8, 11, 9, 6, 13, 0, 3, 18 , 15, 10, 19]
    for key in lista:
        tree1.insert(key)
    tree1.print_tree()

    tree2 = BTree(4)
    for key in range(20):
        tree2.insert(key)
    tree2.print_tree()
    for key in range(20, 200):
        tree2.insert(key)
    tree2.print_tree()

    tree3 = BTree(6)
    for key in range(200):
        tree3.insert(key)
    tree3.print_tree()

if __name__ == "__main__":
    main()