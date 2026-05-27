from abc import ABC, abstractmethod
from graf_mst import graf

class Matrix:

    def __init__(self, shape_or_data: tuple | list[list[int | float]], fill: int | float = 0, *args, **kwargs):  
        if isinstance(shape_or_data, tuple):
            self.rows = shape_or_data[0]
            self.cols = shape_or_data[1]
            self.__matrix = [[fill for _ in range(self.cols)] for _ in range(self.rows)]
        else:
            self.__matrix = shape_or_data
            self.rows = len(self.__matrix)
            self.cols = len(self.__matrix[0])

    
    def __add__(self, other):
        if not isinstance(other, type(self)):
            raise TypeError()
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError()
        
        add_matrix = []

        for row_index in range(self.rows):
            row_add_matrix = []
            for elem1, elem2 in zip(self.__matrix[row_index], other.__matrix[row_index]):
                row_add_matrix.append(elem1 + elem2)
            add_matrix.append(row_add_matrix)
        return Matrix(add_matrix)

    
    def __mul__(self, other):
        if not isinstance(other, type(self)):
            raise TypeError()
        if self.cols != other.rows:
            raise ValueError()
        
        mul_matrix = []

        for row in range(self.rows):
            temp_list = []
            for col in range(other.cols):
                temp_val = 0
                for i in range(self.cols):
                    temp_val += self.__matrix[row][i] * other.__matrix[i][col]
                temp_list.append(temp_val)
            mul_matrix.append(temp_list) 

        return Matrix(mul_matrix)
    
    def __eq__(self, other):
        if not isinstance(other, type(self)):
            raise TypeError()
        if self.rows != other.rows or self.cols != other.cols:
            return False
        
        for row_index in range(self.rows):
            for elem_self, elem_other in zip(self.__matrix[row_index], other.__matrix[row_index]):
                if elem_self != elem_other:
                    return False
        return True

    def __getitem__(self, index):
        return self.__matrix[index]
     
    def __setitem__(self, index, value):    # added for easier chio implementation 
        self.__matrix[index] = value
    
    def __str__(self):
        str_mat = ""
        for row in self.__matrix:
            str_row = "|" + " ".join(f"{elem:2}" for elem in row) + " |"
            str_mat += str_row + "\n"
        return str_mat
        
    def size(self) -> tuple:
        return self.rows, self.cols
    
    def expand_matrix(self, fill = 0):
        for row in self.__matrix:
            row.append(fill)
        self.cols += 1

        new_row = []
        for _ in range(self.cols):
            new_row.append(fill)
        self.__matrix.append(new_row)
        self.rows += 1

    def shrink_matrix(self, idx):
        self.__matrix.pop(idx)
        for row in self.__matrix:
            row.pop(idx)
        self.rows -= 1
        self.cols -= 1


class Node:
    def __init__(self, key, data):
        self.key = key
        self.data = data

    def __eq__(self, other):
        return self.key == other.key

    def __hash__(self):
        return hash(self.key)

    def __repr__(self):
        return str(self.key)
    

class Graph(ABC):

    @abstractmethod
    def is_empty(self):
        pass

    @abstractmethod
    def insert_vertex(self, vtx):
        pass

    @abstractmethod
    def insert_edge(self, vtx1, vtx2, edge):
        pass

    @abstractmethod
    def delete_vertex(self, vtx):
        pass

    @abstractmethod
    def delete_edge(self, vtx1, vtx2):
        pass

    @abstractmethod
    def get_edge(self, vtx1: Node, vtx2: Node) -> int | float:
        pass

    @abstractmethod
    def get_vertex(self, vtx_id):
        pass

    @abstractmethod
    def neighbours(self, vtx_id):
        pass

    @abstractmethod
    def vertices(self):
        pass

class GraphDict(Graph):
    def __init__(self, default_val = 0):
        self.nodes = {}

    def is_empty(self):
        return self.nodes == {}

    def insert_vertex(self, vtx):
        self.nodes[vtx] = {}

    def insert_edge(self, vtx1, vtx2, edge):
        self.nodes[vtx1][vtx2] = edge
        self.nodes[vtx2][vtx1] = edge

    def delete_vertex(self, vtx):
        del self.nodes[vtx]
        for key in self.nodes.keys():
            if vtx in self.nodes[key]:
                del self.nodes[key][vtx]

    def delete_edge(self, vtx1, vtx2):
        if vtx2 in self.nodes[vtx1]:
            del self.nodes[vtx1][vtx2]
        if vtx1 in self.nodes[vtx2]:
            del self.nodes[vtx2][vtx1]

    def get_edge(self, vtx1: Node, vtx2: Node) -> int | float:
        return self.nodes[vtx1][vtx2]
    
    def get_vertex(self, vtx_id):
        return vtx_id

    def neighbours(self, vtx_id):
        return self.nodes[vtx_id].items()

    def vertices(self):
        return self.nodes.keys()
    
def printGraph(g):
    print("------GRAPH------")
    for v in g.vertices():
        print(v, end = " -> ")
        for (n, w) in g.neighbours(v):
            print(n, w, end=";")
        print()
    print("-------------------")

class FindUnion:
    def __init__(self, vtx_number):
        self.p = [x for x in range(vtx_number)] # list comprehension
        self.size = [1 for _ in range(vtx_number)] # also
        self.n = vtx_number

    def find(self, v):
        if self.p[v] == v:
            return v
        return self.find(self.p[v])
    
    def union_sets(self, s1, s2):
        s1_root = self.find(s1)
        s2_root = self.find(s2)

        if s1_root == s2_root:
            return
        elif self.size[s1_root] >= self.size[s2_root]:
            self.p[s2_root] = s1_root
            self.size[s1_root] += self.size[s2_root]
        elif self.size[s1_root] < self.size[s2_root]:
            self.p[s1_root] = s2_root
            self.size[s2_root] += self.size[s1_root]

    def same_component(self, s1, s2):
        return self.find(s1) == self.find(s2)
    
def main():
    def graph_init(graph, list):
        utworzone_wezly = {}

        for litera1, litera2, krawedz in list:
            
            if litera1 not in utworzone_wezly:
                wezel1 = Node(litera1, "")
                utworzone_wezly[litera1] = wezel1
                graph.insert_vertex(wezel1)
                
            if litera2 not in utworzone_wezly:
                wezel2 = Node(litera2, "")
                utworzone_wezly[litera2] = wezel2
                graph.insert_vertex(wezel2)

            graph.insert_edge(utworzone_wezly[litera1], utworzone_wezly[litera2], krawedz)

        return utworzone_wezly
    
    g = GraphDict()
    wezly = graph_init(g, graf)
    graf_sort = sorted(graf, key = lambda x: x[2])

    printGraph(g)
    print(graf_sort)

    uf = FindUnion(len(wezly))
    mst = []
    edge_sum = 0

    for vtx1, vtx2, edge in graf_sort:
        vtx1_int = ord(vtx1) - 65
        vtx2_int = ord(vtx2) - 65
        if not uf.same_component(vtx1_int, vtx2_int):
            uf.union_sets(vtx1_int, vtx2_int)
            mst.append((vtx1, vtx2, edge))
            edge_sum += edge

    print(mst)
    print(edge_sum)


if __name__ == "__main__":
    main()