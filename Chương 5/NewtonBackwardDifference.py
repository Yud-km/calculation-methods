import numpy as np
import math
print("tinh gia tri ham so f(x) = 1/x bang phuong phap Newton lui.")
#bang so lieu x f(x)
x = [0.1, 0.2, 0.3, 0.4]
n = len(x)
def f(x):
    y = math.sin(x)
    return y
f_x = np.zeros(n)
for i in range(n):
    f_x[i] = f(x[i])


#diem noi suy
x0 = 0.46


h = (x[-1] - x[0])/(n-1)
idx = n -1
for i in range(n):
    if x[i] > x0:
        idx = i
        break
s = (x0 - x[idx])/h


def BackwardDifference(x, f_x):
    fx = f_x.copy()
    a = 1
    F = [f_x[idx]]
    for k in range(1, n):
        a = a * (s + k - 1)
        for i in range(k, n):
            fx[i] = fx[i] - f_x[i - 1]
        f_x = fx.copy()
        F.append(a*f_x[idx]/math.factorial(k))
    
    P = 0
    for i in range(idx + 1):
        P = P + F[i]

    print(f'f({x0}) ~ P({x0}) = ', P)
    



if __name__ == '__main__':
    BackwardDifference(x, f_x)