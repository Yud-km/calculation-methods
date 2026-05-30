import numpy as np
import math

print("tinh dao ham f(x) = 1/x bang phuong phap xap xi chuoi Taylor.")
#bang so lieu
x = [3.2, 3.3, 3.4, 3.5, 3.6, 3.7]
n = len(x)


def f(x):
    return 1 / x
f_x = np.zeros(n)
for i in range(n):
    f_x[i] = f(x[i])

x0 = 3.5 # diem tinh dao ham

h = (x[-1] - x[0]) / (n - 1)
idx = n - 1
for i in range(n):
    if x[i] == x0:
        idx = i
        break



def fx(x, f_x):
    y = (f_x[idx + 1] - f_x[idx - 1]) / (2 * h)
    fxxx = -6 / x[0]**4
    for i in range(n):
        fxxx = max(fxxx, -6/x[i]**4)
    error = fxxx * h**2 / 6
    return (y - error)

def fxx(x, f_x):
    y = (f_x[idx + 1] - 2*f_x[idx] + f_x[idx - 1]) / (h**2)
    fxxxx = 24 / x[0]**5
    for i in range(n):
        fxxxx = max(fxxxx, 24/x[i]**5)
    error = fxxxx * h**2 / 12
    return (y - error)



if __name__ == '__main__':
    print(f"f'({x0}) = ", fx(x, f_x))
    print(f'f"({x0}) = ', fxx(x, f_x))