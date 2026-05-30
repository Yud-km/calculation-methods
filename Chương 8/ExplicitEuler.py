# y' = t + y = f(t, y)

import numpy as np
print("giai phuong trinh vi phan thuong y' = y + t bang phuong phap Euler hien.")

a = 0
b = 1
y0 = 1
#chon khoang chia deu
h = 0.2
n = round((b-a)/h)
t = np.zeros(n+1)
for i in range(1,n+1):
    t[i] = t[i-1] + h


y = []
def f(t, y):
    return t + y

for i in range(n + 1):
    if i == 0:
        y_i = y0 + h * f(t[0], y0)
        y.append(y_i)
    else:
        y_i = y[i-1] + h * f(t[i], y[i-1])
        y.append(y_i)


    print(f'n = {i} -> y{i + 1} = ', y[i])