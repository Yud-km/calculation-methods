# giai he phuong trinh su dung pp khu gauss jordan
print('Program to solve system of equations Ax = b using gauss-jordan elimination')



import numpy as np
import random

#khoi tao ma tran vuong 
rows, cols = map(int, input("Enter the number of row and col of the matrix: ").split())
if(rows != cols):
    print("This is not a square matrix.")
    exit()


matrix_A = np.zeros((rows, cols))
for i in range(rows):
    for j in range(cols):
        element = float(input(f'Enter the element A[{i}][{j}]:'))
        #element = random.randint(1, 10)
        matrix_A[i][j] = (float)(element)

print("ma tran A:")
print(matrix_A)


#khoi tao vector b
vector_b = []
for i in range(rows):
    element = float(input(f'Enter the element b[{i}]: '))
    #element = random.randint(1,10)
    vector_b.append(float(element))

print("vector b : ")
print(vector_b)

#b1 tao ma tran mo rong
matrix_A = np.column_stack((matrix_A, vector_b))
print("A's expanded matrix = ")
print(matrix_A)


#b2 ktra phan tu A[0][0] da khac ko chua
def check(matrix_A):
    if(matrix_A[0][0] == 0):
        for i in range(1,rows):
            if(matrix_A[i][0] != 0):
                for j in range(cols):
                    matrix_A[0][j], matrix_A[i][j] = matrix_A[i][j], matrix_A[0][j]
            return


#b3 khu gauss
def gauss_elimination(matrix_A):
    print('Gauss elimination process')
    for j in range(cols):
        for i in range(j + 1, rows):
            #he so trong khu
            em = matrix_A[i][j] / matrix_A[j][j]
            for k in range(cols + 1):
                matrix_A[i][k] = matrix_A[i][k] - matrix_A[j][k] * em
            
            print(matrix_A)
            print()



x = np.zeros(rows)
#b4 qua trinh khu gauss jordan
def gauss_jordan(matrix_A):
    print("Gauss-jordan elimination process")
    for j in range(cols - 1, -1,-1):
        for i in range(j-1, -1, -1):
            em = matrix_A[i][j] / matrix_A[j][j]
            for k in range(cols, -1, -1):
                matrix_A[i][k] = matrix_A[i][k] - matrix_A[j][k] * em

            print(matrix_A)
            print()

    for i in range(rows):
        x[i] = matrix_A[i][rows] / matrix_A[i][i]




if __name__ == '__main__':
    check(matrix_A)
    gauss_elimination(matrix_A)
    gauss_jordan(matrix_A)
    print('Solutions of the system of equation : ')
    print('x = ', x)
