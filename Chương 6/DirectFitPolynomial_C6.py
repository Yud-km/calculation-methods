import numpy as np

print("tinh dao ham f(x) = 1/x bang phuong phap da thuc phu hop truc tiep.")

#bang so lieu
x = [3.4, 3.5, 3.6]
n = len(x)


def f(x):
    return 1 / x
f_x = np.zeros(n)
for i in range(n):
    f_x[i] = f(x[i])

x0 = 3.5 # diem tinh dao ham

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
    print(f'f(x) ~ P(x) = {a[0]}', end = "")
    res = a[0]
    for i in range(1,n):
        if a[i] > 0:
            print(f'+ {a[i]}x^{i}', end = "")
        else :
            print(f'{a[i]}x^{i}', end = "")

    print()
   


def derivative_1(a, x0):
    res = 0
    for i in range(1, n):
        res += a[i] * i * x0**(i-1)
    return res

def derivative_2(a, x0):
    res = 0
    for i in range(2, n):
        res += a[i] * i * (i - 1) * x0**(i - 2)

    return res



if __name__ == '__main__':
    gauss_elimination(matrix_A)
    print(matrix_A)
    solve(matrix_A)
    print(a)
    #in ra P(x)
    polynomial(a)
    print(f"f'({x0}) ~ P'({x0}) = ", derivative_1(a, x0))
    print(f'f"({x0}) ~ P"({x0}) = ', derivative_2(a, x0))