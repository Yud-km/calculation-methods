
import numpy as np
import math

print("tinh dao ham f(x) = 1/x bang phuong phap ngoai suy.")

x1 = [3.4, 3.5, 3.6, 3.7]
x2 = [3.3, 3.5, 3.7]
x = np.array([x1, x2], dtype=object)


n1 = len(x1)
n2 = len(x2)

def f(x):
    return 1 / x

f_x1 = np.zeros(n1)
f_x2 = np.zeros(n2)
for i in range(n1):
    f_x1[i] = f(x1[i])
for i in range(n2):
    f_x2[i] = f(x2[i])
f_x = np.array([f_x1, f_x2], dtype=object)


h1 = (x1[-1] - x1[0]) / (n1 - 1)
h2 = (x2[-1] - x2[0]) / (n2 - 1)
h = [h1, h2]


x0 = 3.5

def fx(x, f_x, h):
    idx = 0
    for i in range(len(x)):
        if x[i] == x0:
            idx = i
            break
    y = (f_x[idx + 1] - f_x[idx - 1]) / (2 * h)
    
    return y


def extrapolation(x, f_x):
    R = 2
    n = 2
    error = np.zeros(x.shape[0] - 1)
    extrapolationValue = np.zeros(x.shape[0])
    for i in range(x.shape[0]):
        extrapolationValue[i] = fx(x[i], f_x[i], h[i])

    while True:
        for i in range(len(error),0,-1):
            error[i-1] = (extrapolationValue[i-1] - extrapolationValue[i])/(R**n - 1)
        for i in range(len(error) - 1):
            extrapolationValue[i] += error[i]

        if len(error) == 1:
            break
        #xoa di phtu cuoi cung cua error
        error = error[:-1]
        n += 2


    print(f"f'({x0}) = ", extrapolationValue[0])



if __name__ == '__main__':
    extrapolation(x, f_x)