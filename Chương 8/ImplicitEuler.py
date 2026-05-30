# y' = t + y = f(t, y)

import numpy as np
from sympy import symbols, Eq , solve

print("giai phuong trinh vi phan thuong y' = y + t bang phuong phap Euler an.")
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


#_________________________________________________________________________
#ham tim nghiem -> su dung newton method
esp = 1e-6

def f(x, i):
    if i == 0:
        return x - y0 - h*(t[1] + x)
    res = x - y[i-1] - h*(t[i+1] + x)
    return res
def approximatingNewton(x, i):
    res = (f(x + esp, i) - f(x, i)) / esp
    return res

def NewtonMethod(y_i, i):
    #chon nghiem ban dau 
    x = y_i
    error1, error2 = 1, 1
    x_next = None
    x_cur = x
    while error1 > esp and error2 > esp:

        x_next = x_cur - (f(x_cur, i) / approximatingNewton(x_cur, i))

        error1 = abs(x_next - x_cur)
        error2 = abs(f(x_next,i))
        x_cur = x_next


    return x_cur
    
#______________________________________________________________________________


# yn = yn-1 + h*f(tn, yn) -> giai pt tim ngiem yn
#cach 1 dung ham cac san
'''
for i in range(n):
    x = symbols('x')
    if i == 0:
        #y_i = y[i-1] + h*(t[i] + y_i)
        equation = Eq((1-h)*x, y0 + t[1]*h)
        solutions = solve(equation, x)
        y_i = max(solutions)
        y.append(y_i)
    else:
        f_x = (1-h)*x - y[i - 1] - t[i+1]*h
        equation = Eq(f_x, 0)
        solutions = solve(equation, x)
        y_i = max(solutions)
        y.append(y_i)

    print(f'n = {i} -> y{i + 1} = ', y[i])
'''
#cach 2 dung pp tinh
yi = NewtonMethod(y0, 0)
y.append(yi)
print(f'n = 0 -> y1 = ', y[0])

for i in range(1,n):
    y_i = NewtonMethod(y[i-1], i)
    y.append(y_i)
    print(f'n = {i} -> y{i + 1} = ', y[i])
    