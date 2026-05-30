import numpy as np
import math
print("tinh gia tri ham so f(x) = 1/x bang phuong phap Newton tien.")
#bang so lieu x f(x)
x = [3.3, 3.4, 3.5, 3.6]
n = len(x)
def f(x):
    y = 1/x
    return y
f_x = np.zeros(n)
for i in range(n):
    f_x[i] = f(x[i])


#diem noi suy
x0 = 3.44
#nut cach deu 
h = (x[-1] - x[0])/(n - 1)


#xac dinh s
idx = 0
for i in range(n):
    if x[i] < x0:
        idx = i
s = (x0 - x[idx]) / h


def forwardDifference(x, f_x, x0):
    print(f_x)
    P = f_x[idx]
    a = 1#he so 

    for k in range(1, n):
        print(k)
        a = a * (s - (k-1))
        for i in range(n - k):
            f_x[i] = f_x[i+1] - f_x[i]
            print(f_x[i], end=" ")
        if n -idx > k:
            P = P + a * f_x[idx] / math.factorial(k)
        print()

    print(f'f({x0}) ~ P({x0}) = ', P)



if __name__ == '__main__':
    forwardDifference(x, f_x, x0)



