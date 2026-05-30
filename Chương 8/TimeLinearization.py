# y' = y  + t = f(t, y)

import numpy as np


a = 0
b = 1
h = 0.
y0 = 1
n = round((b-a)/h)
t = np.zeros(n + 1)
for i in range(1,n + 1):
    t[i] = t[i-1] + h


def f(t, y):
    return (t + y)

def ft(t, y):
    return 1

def fy(t, y):
    return 1


y = []


for i in range(n + 1):
    if i == 0:
        y_i = (y0 + h*f(t[0], y0) + h**2 * ft(t[0], y0) - fy(t[0], y0)) / (1 - h*fy(t[0], y0))
        y.append(y_i)
    else:
        y_i = (y[i-1] + h*f(t[i], y[i-1]) + h**2 * ft(t[i], y[i-1]) - fy(t[i], y[i-1])) / (1 - h*fy(t[i], y[i-1]))
        y.append(y_i)

    print(f'n = {i} -> y{i+1} = ', y[i])