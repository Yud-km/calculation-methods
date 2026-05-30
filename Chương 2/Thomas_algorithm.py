# giai he phuong trinh su dung thuat toan thomas
print('Program to solve system of equations Ax = b by Thomas algorithm')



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

#chuyen ma tran A thanh ma tran a(nx3)
matrix_a = np.zeros((rows, 3))
def bien_doi():
    for i in range(rows):
        k = 0
        for j in range(i - 1, i + 2):
            if j == -1 or j == rows:
                k = k + 1
                continue
            else:
                matrix_a[i][k] = matrix_A[i][j]
                k = k + 1
 


print("Ma tran A' = ")
bien_doi()
print(matrix_a)
del matrix_A            


#khoi tao vector b
vector_b = []
for i in range(rows):
    #element = float(input(f'Enter the element b[{i}]: '))
    element = random.randint(1,10)
    vector_b.append(float(element))

print("vector b : ")
print(vector_b)



#thuat toan thomas
def Thomas(matrix_a):
    #giu nguyen phan tu hang dau tien cua matran A' va vector b
    for i in range(1,rows):
        em = matrix_a[i][0] / matrix_a[i-1][1]
        matrix_a[i][1] -= em * matrix_a[i-1][2]
        vector_b[i] -= em * vector_b[i-1]
        matrix_a[i][0] = em


x = np.zeros(rows)
def giai_nguoc(matrix_a):
    for i in range(rows - 1, -1, -1):
        if i == rows - 1:
            x[i] = vector_b[i] / matrix_a[rows - 1][1]
        else:
            x[i] = (vector_b[i] - x[i+1] * matrix_a[i][2]) / matrix_a[i][1]
    



if __name__ == '__main__':
    Thomas(matrix_a)
    giai_nguoc(matrix_a)
    print('The solutions of the system of equations Ax = b : ')
    print('x = ')
    print(x)