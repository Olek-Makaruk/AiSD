from abc import ABC, abstractmethod
import copy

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

def transpose(matrix: Matrix) -> Matrix:
    rows_old, cols_old = matrix.size()

    transposed_matrix = []
    
    for col_index in range(cols_old):
        transposed_matrix_row = []
        for row_index in range(rows_old):
            transposed_matrix_row.append(matrix[row_index][col_index])
        transposed_matrix.append(transposed_matrix_row)

    return Matrix(transposed_matrix)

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
    def get_edge(self, vtx1, vtx2):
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

    def get_edge(self, vtx1, vtx2):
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

def ullmann(in_use, current_row, M, adj_G, adj_P, isomorph_list, calls):
    calls += 1
    if current_row == M.rows:
        # P = M(MG)^T
        if adj_P.mat == M * transpose(M * adj_G.mat):
            isomorph_list.append(M)
        return calls
    for idx, col in enumerate(in_use):
        if col is False:
            in_use[idx] = True
            M[current_row][:] = [1 if x == idx else 0 for x in range(M.cols)]
            calls = ullmann(in_use, current_row + 1, M, adj_G, adj_P, isomorph_list, calls)
            in_use[idx] = False
    return calls 

def ullmann_20(in_use, current_row, M, adj_G, adj_P, isomorph_list, calls):
    calls += 1
    M_copy = copy.deepcopy(M)
    if current_row == M_copy.rows:
        # P = M(MG)^T
        if adj_P.mat == M_copy * transpose(M_copy * adj_G.mat):
            isomorph_list.append(M_copy)
        return calls
    for idx, col in enumerate(in_use):
        if col is False and M[current_row][idx] != 0:
            in_use[idx] = True
            M_copy[current_row][:] = [1 if x == idx else 0 for x in range(M.cols)]
            calls = ullmann_20(in_use, current_row + 1, M_copy, adj_G, adj_P, isomorph_list, calls)
            in_use[idx] = False
    return calls

def ullmann_30(in_use, current_row, M, adj_G, adj_P, isomorph_list, calls):
    calls += 1
    M_copy = copy.deepcopy(M)
    prune(M_copy, adj_G, adj_P)
    if current_row == M_copy.rows:
        # P = M(MG)^T
        if adj_P.mat == M_copy * transpose(M_copy * adj_G.mat):
            isomorph_list.append(M_copy)
        return calls
    for idx, col in enumerate(in_use):
        if col is False and M_copy[current_row][idx] != 0:
            in_use[idx] = True

            M_next = copy.deepcopy(M_copy)
            M_next[current_row][:] = [1 if x == idx else 0 for x in range(M.cols)]
            
            calls = ullmann_30(in_use, current_row + 1, M_next, adj_G, adj_P, isomorph_list, calls)
            in_use[idx] = False
    return calls

def create_M0(adj_G, adj_P):
    M0_rows = adj_P.mat.rows
    M0_cols = adj_G.mat.cols

    M0 = Matrix((M0_rows, M0_cols))
    for i, _ in enumerate(M0):
        for j, _ in enumerate(M0[i]):
            deg_P = len(list(adj_P.neighbours(i)))
            deg_G = len(list(adj_G.neighbours(j)))

            if deg_P <= deg_G:
                M0[i][j] = 1

    return M0

# G - wiekszy
# P - mniejszy
# vj - G
# vi - P
# M - i x j

def prune(M, adj_G, adj_P):
    changed = True

    while changed:
        changed = False

        for i, _ in enumerate(M):
            for j, _ in enumerate(M[i]):
                if M[i][j] == 1:

                    for x, edge_x in adj_P.neighbours(i):
                        # jeżeli nie istnieje sąsiad y wierzchołka j grafu G taki że M[x][y] = 1
                        found_corresponding_neighbour = False
                        for y, edge_y in adj_G.neighbours(j):
                            
                            if M[x][y] == 1:
                                found_corresponding_neighbour = True
                                break

                        if not found_corresponding_neighbour:
                            M[i][j] = 0
                            changed = True
                            break




def main():
    graph_G = [ ('A','B',1), ('B','F',1), ('B','C',1), ('C','D',1), ('C','E',1), ('D','E',1)]
    graph_P = [ ('A','B',1), ('B','C',1), ('A','C',1)]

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
    
    G = GraphMatrix()
    P = GraphMatrix()

    wezlyG = graph_init(G, graph_G)
    wezlyP = graph_init(P, graph_P)

    # ullmann 3.0 - z pruningiem
    M0 = create_M0(G, P)

    inuse = [False for _ in range(G.mat.cols)]
    iso = []

    calls = ullmann_30(inuse, 0, M0, G, P, iso, 0)

    print(f"{len(iso)} {calls}")

    
if __name__ == "__main__":
    main()