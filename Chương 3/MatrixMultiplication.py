import numpy as np

def matrixMultiplication(matrix_A, matrix_B):
    #chuyen kieu list ve kieu ma tran de dung ham shape
    matrix_A = np.array(matrix_A)
    matrix_B = np.array(matrix_B)

    row_A , col_A = matrix_A.shape
    row_B , col_B = matrix_B.shape
    if col_A != row_B:
        return 
    
    #creata matrx_C = A * B
    matrix_C = np.zeros((row_A, col_B))
    for i in range (0, row_A):
        for j in range (0, col_B):
            for k in range (0, col_A):
                matrix_C[i][j] += matrix_A[i][k] * matrix_B[k][j]

    
    return matrix_C

