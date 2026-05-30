#giai he phuong trinh bang phan ly LU
# A = LU
# Lb' = b
# Ux = b'


import numpy as np
import random


print('Program to solve system of equations Ax = b using LU factorization method.')


#khoi tao ma tran A va vector b
#khoi tao ma tran vuong 
rows, cols = map(int, input("Enter the number of row and col of the matrix: ").split())
if(rows != cols):
    print("This is not a square matrix.")
    exit()


matrix_A = np.zeros((rows, cols))
for i in range(rows):
    for j in range(cols):
        #element = float(input(f'Enter the element A[{i}][{j}]:'))
        element = random.randint(1, 10)
        matrix_A[i][j] = (float)(element)

print("ma tran A:")
print(matrix_A)


#khoi tao vector b
vector_b = []
for i in range(rows):
    #element = float(input(f'Enter the element b[{i}]: '))
    element = random.randint(1,10)
    vector_b.append(float(element))

print("vector b : ")
print(vector_b)


#khoi tao matran L
L = np.zeros((rows,cols))


#khu gauss tao ma tran U
def check(matrix_A):
    if(matrix_A[0][0] == 0):
        for i in range(1,rows):
            if(matrix_A[i][0] != 0):
                for j in range(cols):
                    matrix_A[0][j], matrix_A[i][j] = matrix_A[i][j], matrix_A[0][j]
            return

def gauss_elimination(matrix_A):
    for j in range(cols):
        for i in range(j + 1, rows):
            #he so trong khu
            em = matrix_A[i][j] / matrix_A[j][j]
            L[i][j] = em

            for k in range(cols):
                matrix_A[i][k] = matrix_A[i][k] - matrix_A[j][k] * em
        L[j][j] = 1

    return matrix_A


check(matrix_A)
U = gauss_elimination(matrix_A)

print('U: ')
print(U)
print('L: ')
print(L)


vector_b1 = np.zeros(rows)
#giai xuoi Lb' = b
def giai_xuoi(L):
    vector_b1[0] = vector_b[0]
    for i in range(1,rows):
        for k in range(i):
            vector_b[i] -= L[i][k] * vector_b1[k]
        vector_b1[i] = vector_b[i]

giai_xuoi(L)
print("b' = : ")
print(vector_b1)


#giai nguoc Ux = b'
x = np.zeros(rows)
def giai_nguoc(U):
    for i in range(rows - 1, -1,-1):
        for j in range(cols - 1, i - 1, -1):
            if i == j:
                x[i] = vector_b1[i] / U[i][i]
            else:
                vector_b1[i] = vector_b1[i] - x[j] * U[i][j]

giai_nguoc(U)
print('solutions of the system of equations Ax = b :')
print('x = ', x)

