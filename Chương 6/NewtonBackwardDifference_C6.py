import numpy as np
import math

print("tinh dao ham f(x) = 1/x bang phuong phap Newton lui.")
#bang so lieu
x = [3.2, 3.3, 3.4, 3.5, 3.6]
n = len(x)


def f(x):
    return 1 / x
f_x = np.zeros((n,n))
for i in range(n):
    f_x[0][i] = f(x[i])

x0 = 3.5 # diem tinh dao ham
idx = n - 1
for i in range(n):
    if x[i] >= x0:
        idx = i
        break


#khoang chia
h = (x[-1] - x[0]) / (n-1)
s = (x0 - x[idx]) / h
print('idx s h',idx, s, h)


#bang sai phan lui
def table(x):
    global f_x
    fx = np.zeros(n)
    for i in range(n):
        fx[i] = f_x[0][i]

    for k in range(1, n):
        for i in range(k, n):
            fx[i] = fx[i] - f_x[k-1][i - 1]
        for i in range(k, n):
            f_x[k][i] = fx[i]
    print('Bang sai phan lui: ')
    print(f_x)




#voi s = 0
def one_sideBackwardDifference():
    fx = 0
    fxx = 0
    for k in range(1, n):
        fx += f_x[k][idx] / math.factorial(k)
        if k != 1:
            fxx += f_x[k][idx]

    print(f"f'({x0}) = ", fx / h)
    print(f'f"({x0}) = ', fxx / h**2)



#voi s = -1
def backwardDifference():
    fx = (f_x[1][idx] - f_x[2][idx]/math.factorial(2) - f_x[3][idx]/math.factorial(3))/h
    fxx = f_x[2][idx] / h**2
    print(f"f'({x0}) = ", fx / h)
    print(f'f"({x0}) = ', fxx / h**2)



if __name__ == '__main__':
    table(x)
    if s == 0:
        one_sideBackwardDifference()
    else:
        backwardDifference()