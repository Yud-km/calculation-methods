import numpy as np
import math

print("Tim duong thang di qua cac diem bang phuong phap xap xi duong thang.")

x = [-1.1, 2.1, 3.2, 4.4, 5.2]
Y = [0.78, 7.3, 9.2, 11.9, 13.3]
n = len(x)

#chon ham xap xi dang y = a + bx-> tim he so a b
# do chenh lech ei = Yi - yi = Yi - a - bxi
matrix_A = np.zeros((2,2))
vector_b = np.zeros(2)

matrix_A[0][0] = n
matrix_A[0][1] = sum(x)
matrix_A[1][0] = matrix_A[0][1]
for i in range(n):
    matrix_A[1][1] += x[i]**2

print(matrix_A)
print()
for i in range(n):
    vector_b[0] += Y[i]
    vector_b[1] += Y[i] * x[i]
print(vector_b)


matrix_A = np.column_stack((matrix_A, vector_b))
print(matrix_A)


#solve gauss to find a b
#khu gauss
def gauss_elimination(matrix_A):
    for j in range(2):
        for i in range(j + 1, 2):
            #he so trong khu
            em = matrix_A[i][j] / matrix_A[j][j]
            for k in range(2 + 1):
                matrix_A[i][k] = matrix_A[i][k] - matrix_A[j][k] * em

    print(matrix_A)


#he so cua duong thang
a = np.zeros(2)

#giai nguoc 
def solve(matrix_A):
    for i in range(2 - 1, -1,-1):
        vector_b[i] = matrix_A[i][2]
        for j in range(2 - 1, i - 1, -1):
            if i == j:
                a[i] = vector_b[i] / matrix_A[i][i]
            else:
                vector_b[i] = vector_b[i] - a[j] * matrix_A[i][j]



if __name__ == '__main__':
    gauss_elimination(matrix_A)
    solve(matrix_A)
    if a[1] >= 0:
        print(f'Duong thang tot nhat di qua cac diem tren: y = {a[0]} + {a[1]}x')
    else :
        print(f'Duong thang tot nhat di qua cac diem tren: y = {a[0]} {a[1]}x')
