# y' = t + y = f(t, y)

import numpy as np

print("giai phuong trinh vi phan thuong y' = y + t bang phuong phap Runge-kutta bac 2.")
a = 0
b = 1
y0 = 1
#chon khoang chia deu
h = 0.1
n = round((b-a)/h)
t = np.zeros(n+1)
for i in range(1,n+1):
    t[i] = t[i-1] + h



y = []
def f(t, y):
    return t + y



for i in range(n):
    if i == 0:
        k1 = f(t[0], y0) * h
        k2 = f(t[0]+h, y0 + k1) * h
        y_i = y0 + (k1 + k2)/2
        y.append(y_i)
    else:
        k1 = f(t[i],y[i-1]) * h
        k2 = f(t[i]+h, y[i-1] + k1) * h
        y_i = y[i-1] + (k1 + k2)/2
        y.append(y_i)
    
    print(f'n = {i} -> y{i + 1} = ', y[i])