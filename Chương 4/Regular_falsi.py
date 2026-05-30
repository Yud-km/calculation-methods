import numpy as np

print('Chuong trinh giai nghiem phuong trinh f(x) = x^3 - x^2 - 15x + 1 = 0 bang phuong phap Regular falsi.')

#______________________________________Khoi tao________________________________________

#[a, b] doan chua nghiem cua pt f(x) = 0
#f(x) = x^3 - x^2 - 15x + 1 = 0
a = 4
b = 5
#dieu kien dung 
eps = 1e-6
def f(x):
    y = x**3 - x**2 - 15*x + 1
    return y

#_______________________________________________________________________________________



#__________________________________Regular - falsi______________________________________


def regularFalsi(a, b):
    f_a , f_b = 0 , 0
    x = None
    error1, error2 = 1, 1
    while error1 > eps and error2 > eps:
        f_a = f(a)
        f_b = f(b)
        c = a - f_a * ((b - a) / (f_b - f_a))
        f_c = f(c)
        if f_a == 0:
            return a
        if f_b == 0:
            return b
        if f_c == 0:
            return c
        x = c
        if f_a * f_c < 0:
            b = c
        else:
            a = c
        
        error1 = abs(b - a)
        error2 = abs(f_c)


    return x


#_______________________________________________________________________________________



if __name__ == '__main__':
    if f(a) * f(b) > 0:
        print("nghiem cua pt f(x) = 0 ko thuoc doan [a, b]")
    else:
        x = regularFalsi(a, b)
        print('nghiem pt f(x) = 0 co 1 nghiem thuoc [a, b]: ', x)