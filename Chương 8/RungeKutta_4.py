# y' = t + y = f(t, y)

import numpy as np

print("giai phuong trinh vi phan thuong y' = y + t bang phuong phap Runge-kutta bac 4.")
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
# y' = 1 - y
def f(t, y):
    return t + y



for i in range(n):
    if i == 0:
        del_y1 = h * f(t[0]      , y0)
        del_y2 = h * f(t[0] + h/2, y0 + del_y1/2)
        del_y3 = h * f(t[0] + h/2, y0 + del_y2/2)
        del_y4 = h * f(t[0] + h  , y0 + del_y3)
        y_i = y0 + (del_y1 + 2*del_y2 + 2*del_y3 + del_y4)/6
        y.append(y_i)
    else:
        del_y1 = h * f(t[i], y[i-1])
        del_y2 = h * f(t[i] + h/2, y[i-1] + del_y1/2)
        del_y3 = h * f(t[i] + h/2, y[i-1] + del_y2/2)
        del_y4 = h * f(t[i] + h, y[i-1] + del_y3)
        y_i = y[i-1] + (del_y1 + 2*del_y2 + 2*del_y3 + del_y4)/6
        y.append(y_i)
        
    print(f'n = {i} -> y{i + 1} = ', y[i])
