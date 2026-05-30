import numpy as np

print('Chuong trinh giai nghiem phuong trinh f(x) = x^3 - x^2 - 15x + 1 = 0 bang phuong phap 1 diem.')

#______________________________________Khoi tao________________________________________

#[a, b] doan chua nghiem cua pt f(x) = 0
#f(x) = x^3 - x^2 - 15x + 1 = 0
a = 4
b = 5
#dieu kien dung 
eps = 1e-10
def f(x):
    y = x**3 - x**2 - 15*x + 1
    return y


def g(x):
    y = (x**2 + 15*x - 1)**(1/3)
    return y

def derivative_g(x):
    y = 1/3 * (2*x + 15) * (x**2 +15*x -1)**(-2/3)
    return y

#_______________________________________________________________________________________

#xac dinh nghiem ban dau
x0 = 4.5
'''
ok = True
for i in range(a, b, (a-b)/19):
    if derivative_g(i) < 0:
        ok = False
        break

if ok:
    #chon nghiem bat ki trong khoang [a, b]
    x0 = 4.5
else:
    #chon theo quy tac
    c = (a + b) / 2
    if f(a) * f(c) < 0:
        x0 = a
    else:
        x0 = b
'''

#____________________________________fixed-point iteration______________________________


def fixedPointIteration(x0):
    error1 , error2 = 1 , 1
    x_next = None
    x_cur = x0
    while error1 > eps and error2 >eps:
        x_next = g(x_cur)
        error1 = abs(x_next - x_cur)
        error2 = abs(f(x_next))
        x_cur = x_next


    return x_cur


#_______________________________________________________________________________________




if __name__ == '__main__':
    x = fixedPointIteration(x0)
    print('nghiem cua pt f(x) = 0 :', x)