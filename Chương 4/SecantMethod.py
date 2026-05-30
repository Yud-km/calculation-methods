import numpy as np

print('Chuong trinh giai nghiem phuong trinh f(x) = x^3 - x^2 - 15x + 1 = 0 bang phuong phap secant.')

#______________________________________Khoi tao________________________________________

#f(x) = x^3 - x^2 - 15x + 1 = 0
#tim 2 nghiem ban dau cua pt
x0 = 5
x1 = 3

#dieu kien dung 
eps = 1e-6
def f(x):
    y = x**3 - x**2 - 15*x + 1
    return y


def derivative_g(X0, x1):
    y = (f(x1) - f(x0)) / (x1 - x0)
    return y

def derivative_f(x):
    y = 3 * x**2 - 2 * x - 15
    return y

#_______________________________________________________________________________________

'''
#cach chon nghiem ban dau
#xac dinh khoang nghiem cua f(x)
a = 4
b = 5
c = b - (derivative_f(b)*(b - a) / (derivative_f(b) - derivative_f(a)))
if derivative_f(a) * derivative_f(c) > 0:
    x0 = b
    x1 = c
else:
    x0 = a
    x1 = c
'''

#_____________________________________Secant method_____________________________________


def secantMethod(x0, x1):
    error1 , error2 = 1 , 1
    x_next = None
    x_cur = x1
    x_prev = x0
    while error1 > eps and error2 > eps:
        x_next = x_cur - (f(x_cur) / derivative_g(x_prev, x_cur))
        error1 = abs(x_next - x_cur)
        error2 = abs(f(x_next))
        x_prev = x_cur
        x_cur = x_next


    return x_cur


#_______________________________________________________________________________________



if __name__ == '__main__':
    x = secantMethod(x0, x1)
    print('nghiem cua pt f(x) = 0:', x)
