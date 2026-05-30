import numpy as np
import math

print('tinh [∫(1/x) dx] bang phuong phap da thuc phu hop truc tiep.')
#bang so lieu x f(x)
x = [3.1, 3.5, 3.9]
n = len(x)
def f(x):
    y = 1/x
    return y
f_x = np.zeros(n)
for i in range(n):
    f_x[i] = f(x[i])



#tao da thuc P(x) bac n - 1 ~ f(x)

#tao ma tran
matrix_A = np.zeros((n,n))
for j in range(n):
    for i in range(n):
        matrix_A[i][j] = x[i]**j


#tao ma tran mo rong
matrix_A = np.column_stack((matrix_A, f_x))
print(matrix_A)



#khu gauss
def gauss_elimination(matrix_A):
    for j in range(n):
        for i in range(j + 1, n):
            #he so trong khu
            em = matrix_A[i][j] / matrix_A[j][j]
            for k in range(n + 1):
                matrix_A[i][k] = matrix_A[i][k] - matrix_A[j][k] * em

#vector luu he so cua da thuc
a = np.zeros(n)
# giai nguoc
def solve(matrix_A):
    for i in range(n - 1, -1,-1):
        f_x[i] = matrix_A[i][n]
        for j in range(n - 1, i - 1, -1):
            if i == j:
                a[i] = f_x[i] / matrix_A[i][i]
            else:
                f_x[i] = f_x[i] - a[j] * matrix_A[i][j]


#in da thuc P(x)
def polynomial(a):
    print(f'P(x) = {a[0]}', end = "")
    for i in range(1,n):
        if a[i] > 0:
            print(f'+ {a[i]}x^{i}', end = "")
        else :
            print(f'{a[i]}x^{i}', end = "")
    print()



# can tinh tich phan 
b = x[-1]
c = x[0]
#tinh tich phan theo da thuc vua tim duoc
def integral(a):
    res = 0
    for i in range(n):
        res = res + a[i] * b**(i+1) / (i+1) - a[i] * c**(i+1) / (i+1)

    return res



if __name__ == '__main__':
    gauss_elimination(matrix_A)
    solve(matrix_A)
    polynomial(a)
    print(f'[∫(1/x) dx] ({c}, {b}) = ', integral(a))