import numpy as np

print('Chuong trinh giai nghiem phuong trinh f(x) = x^3 - x^2 - 15x + 1 = 0 bang phuong phap Newton.')

#______________________________________Khoi tao________________________________________
#f(x) = x^3 - x^2 - 15x + 1 = 0
#chon nghiem ban dau 
x = 4.5

#dieu kien dung 
eps = 1e-6
def f(x):
    y = x**3 - x**2 - 15*x + 1
    return y


def derivative_f(x):
    y = 3 * x**2 - 2 * x - 15
    return y

#________________________________________________________________________________________



#newton xap xi
def approximatingNewton(x):
    y = (f(x + eps) - f(x)) / eps
    return y



#__________________________________________Newton method__________________________________


def newtonMethod(x):
    error1, error2 = 1, 1
    x_next = None
    x_cur = x
    while error1 > eps and error2 > eps:
        x_next = x_cur - (f(x_cur) / derivative_f(x_cur))
        #x_next = x_cur - (f(x_cur) / approximatingNewton(x_cur))

        error1 = abs(x_next - x_cur)
        error2 = abs(f(x_next))
        x_cur = x_next


    return x_cur


#________________________________________________________________________________________




if __name__ == '__main__':
    X = newtonMethod(x)
    print('nghiem cua pt f(x): ', X)