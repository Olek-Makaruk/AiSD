#skonczone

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

def transpose(matrix: Matrix) -> Matrix:
    rows_old, cols_old = matrix.size()

    transposed_matrix = []
    
    for col_index in range(cols_old):
        transposed_matrix_row = []
        for row_index in range(rows_old):
            transposed_matrix_row.append(matrix[row_index][col_index])
        transposed_matrix.append(transposed_matrix_row)

    return Matrix(transposed_matrix)

def chio(matrix: Matrix, divider: float = 1) -> float:
    n, m = matrix.size()
    if n != m:
        raise ValueError("Macierz nie jest rozmiaru n x n")
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return ((matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]) / divider)
    
    if matrix[0][0] == 0:
        found_non_zero_row = False
        for col_index in range(n):
            if matrix[0][col_index] != 0:
                found_non_zero_row = True
                break
        if not found_non_zero_row: # clause for finding row with only zeros, if False then matrix is singular
            return 0.0

        found_non_zero_col = False
        for row_index in range(1, n):
            if matrix[row_index][0] != 0:
                matrix[0], matrix[row_index] = matrix[row_index], matrix[0] # row flip changes determinant sign to opposite, check needed because of possible ZeroDivisionError
                divider *= -1
                found_non_zero_col = True
                break
        if not found_non_zero_col: # clause for finding column with only zeros, if False then matrix is singular
            return 0.0

    matrix_of_dets = []
    div_new = divider * (matrix[0][0] ** (n-2))

    for i in range(1, n):
        matrix_of_dets_row = []
        for j in range(1, n):
            matrix_of_dets_row.append(matrix[0][0] * matrix[i][j] - matrix[0][j] * matrix[i][0])
        matrix_of_dets.append(matrix_of_dets_row)

    return chio(Matrix(matrix_of_dets), div_new)
    
def main():
    m1 = Matrix(
    [ [1, 0, 2],
    [-1, 3, 1] ]
    )
    
    m2 = Matrix((2,3),1)
    
    m3 = Matrix(
    [ [3, 1],
    [2, 1],
    [1, 0]]
    )

    print(transpose(m1))
    print(m1 + m2)
    print(m1 * m3)

    mat_chio_1 = Matrix([
    [5 , 1 , 1 , 2 , 3],
    [4 , 2 , 1 , 7 , 3],
    [2 , 1 , 2 , 4 , 7],
    [9 , 1 , 0 , 7 , 0],
    [1 , 4 , 7 , 2 , 2]
    ])

    mat_chio_2 = Matrix([
    [0 , 1 , 1 , 2 , 3],
    [4 , 2 , 1 , 7 , 3],
    [2 , 1 , 2 , 4 , 7],
    [9 , 1 , 0 , 7 , 0],
    [1 , 4 , 7 , 2 , 2]
    ])

    mat_chio_3 = Matrix([
    [0 , 0 , 0 , 0 , 0],
    [4 , 2 , 1 , 7 , 3],
    [2 , 1 , 2 , 4 , 7],
    [9 , 1 , 0 , 7 , 0],
    [1 , 4 , 7 , 2 , 2]
    ])

    mat_chio_4 = Matrix([
    [0 , 1 , 1 , 2 , 3],
    [0 , 2 , 1 , 7 , 3],
    [0 , 1 , 2 , 4 , 7],
    [0 , 1 , 0 , 7 , 0],
    [0 , 4 , 7 , 2 , 2]
    ])

    mat_chio_5 = Matrix([[1, 2, 6], [4, 13, 5], [7, 10, 9]])

    print(chio(mat_chio_1))
    print(chio(mat_chio_2))
    print(chio(mat_chio_3))
    print(chio(mat_chio_4))
    print(chio(mat_chio_5))

if __name__ == "__main__":
    main()