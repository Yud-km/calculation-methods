import numpy as np
import math

print("tinh gia tri ham so f(x) = 1/x bang phuong phap Newton tien.")
#bang so lieu
x = [3.5, 3.6, 3.7, 3.8]
n = len(x)


def f(x):
    return 1 / x
f_x = np.zeros((n,n))
for i in range(n):
    f_x[0][i] = f(x[i])

x0 = 3.5 # diem tinh dao ham
idx = 0
for i in range(n):
    if x[i] > x0:
        idx = i - 1
        break


#khoang chia
h = (x[-1] - x[0]) / (n-1)
s = (x0 - x[idx]) / h


#tao bang sai phan tien
def dividedTable(x):
    global f_x
    for k in range(1, n):
        for i in range(n - k):
            f_x[k][i] = f_x[k-1][i+1] - f_x[k-1][i]

    print(f_x)


#voi s = 0 -> sai phan 1 phia
def one_sideForwardDifference():
    fx , fxx = 0 , 0
    for k in range(1, n - idx):
        if k % 2 == 0:
            fx -= f_x[k][idx] / k
        else:
            fx += f_x[k][idx] / k
    
    for k in range(2, n - idx):
        if k % 2 == 0:
            fxx += f_x[k][idx]
        else:
            fxx -= f_x[k][idx]

    print(f"f'({x0}) = ", fx / h)
    print(f'f"({x0}) = ', fxx / h**2)



#voi s = 1
def forwardDifference():
    fx = f_x[1][idx] + f_x[2][idx]/2 - f_x[3][idx]/6
    fxx = f_x[2][idx]
    '''
    for k in range(2, n - idx):
        if k % 2 == 0:
            fx += f_x[k][idx] / math.factorial(k)
        else:
            fx -= f_x[k][idx] / math.factorial(k)
    '''

    print(f"f'({x0}) = ", fx / h)
    print(f'f"({x0}) = ', fxx / h**2)




if __name__ == '__main__':
    dividedTable(x)
    if s == 0:
        one_sideForwardDifference()
    else:
        forwardDifference()