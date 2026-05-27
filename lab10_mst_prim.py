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

class GraphMatrix(Graph):
    
    def __init__(self, default_val = 0):
        self.mat = Matrix((0,0))
        self.vtx_list = []
        self.default_val = default_val

    def is_empty(self):
        return self.mat.size() == (0,0)

    def insert_vertex(self, vtx):
        self.vtx_list.append(vtx)
        self.mat.expand_matrix()

    def insert_edge(self, vtx1, vtx2, edge):
        idx1 = self.vtx_list.index(vtx1)
        idx2 = self.vtx_list.index(vtx2)

        self.mat[idx1][idx2] = edge
        self.mat[idx2][idx1] = edge

    def delete_vertex(self, vtx):
        idx = self.vtx_list.index(vtx)
        self.vtx_list.pop(idx)
        self.mat.shrink_matrix(idx)

    def delete_edge(self, vtx1, vtx2):
        idx1 = self.vtx_list.index(vtx1)
        idx2 = self.vtx_list.index(vtx2)

        self.mat[idx1][idx2] = self.default_val
        self.mat[idx2][idx1] = self.default_val

    def get_edge(self, vtx1, vtx2):
        idx1 = self.vtx_list.index(vtx1)
        idx2 = self.vtx_list.index(vtx2)

        return self.mat[idx1][idx2]
    
    def get_vertex(self, vtx_id):
        return self.vtx_list[vtx_id]

    def neighbours(self, vtx_id):
        vtx_row = self.mat[vtx_id]
        for idx, edge in enumerate(vtx_row):
            if edge != self.default_val:
                yield (idx, edge)

    def vertices(self):
        for i in range(self.mat.rows):
            yield i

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

def mst_prim(graph: Graph, start_vtx: Node):

    intree = {}
    distance = {}
    parent = {}

    for vtx in graph.vertices():
        intree[vtx] = False
        distance[vtx] = float('inf')
        parent[vtx] = None

    mst = GraphDict()

    edge_sum = 0
    v = start_vtx
    mst.insert_vertex(v)

    while not intree[v]:
        intree[v] = True
        for neighbour, edge in graph.neighbours(v):
            if edge < distance[neighbour] and not intree[neighbour]:
                distance[neighbour] = edge
                parent[neighbour] = v

        next_v = None
        min_dist = float('inf')

        for u in graph.vertices():
            if not intree[u] and distance[u] < min_dist:
                next_v = u
                min_dist = distance[u]

        if next_v is None:
            break

        mst.insert_vertex(next_v)
        mst.insert_edge(next_v, parent[next_v], min_dist)
        edge_sum += min_dist

        v = next_v

    return mst, edge_sum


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

    start_vtx = wezly['A']

    mst, edge_sum = mst_prim(g, start_vtx)
    
    printGraph(mst)
    # print(edge_sum)

if __name__ == "__main__":
    main()