import numpy as np
import matplotlib.pyplot as plt
import math


print('Chuong trinh giai nghiem phuong trinh f(x) = x^3 - x^2 - 15x + 1 = 0 bang phuong phap chia doi khoang.')

#______________________________________Khoi tao________________________________________

#[a, b] doan chua nghiem cua pt f(x) = 0
#f(x) = x^3 - x^2 - 15x + 1 = 0
#a = 4
#b = 5

#fx = e^x -2x - 2
a = 1
b = 2
#dieu kien dung 
eps = 1e-4
def f(x):
    #y = x**3 - x**2 - 15*x + 1
    y = math.exp(x) - 2*x - 2
    #s = (x - 0.65)/ 0.1
    #y = 1.91554 - 2 + s*0.20146 + s*(s-1)*0.02119 / 2 + s*(s-1)*(s-2)*(3.61e-3 / 6) #+ s*(s-1)*(s-2)*(s-3)*(-5.31e-3 / 24) + s*(s-1)*(s-2)*(s-3)*(s-4)*(0.0139 / 120)
    #y = 1.91554 - 2 + (x - 0.65)*0.20146/0.1 + (x-0.65)*(x-0.75)*0.02119/(2 * 0.1 * 0.1) +(x-0.65)*(x-0.75)*(x-0.85)*3.61e-3 / (6 * 0.1**3)
    return y

#_______________________________________________________________________________________


#_______________________________________Bisection_______________________________________


data = []
def bisection(a,  b):
    f_a , f_b = 0 , 0
    x = None
    error1, error2 = 1, 1
    loop = 1
    while error1 > eps and error2 > eps:
        c = (a + b) / 2
        f_c = f(c)
        f_a = f(a)
        f_b = f(b)
        
        data_e = [loop, a, b, f_c]
        data.append(data_e)
        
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
        loop += 1

    
    return x


#_______________________________________________________________________________________


'''
#do thi 
def graph ():
    plt.xlim(-10, 10)
    plt.ylim(-30, 30)
    x = np.linspace(-10, 10, 500)
    #ve do thi
    plt.plot(x, f(x), label = 'f(x) = x^3 - x^2 - 15x + 1')
    # Tìm điểm giao điểm với trục Ox
    intersection_x = np.roots(np.array([1, -1, -15, 1]))
    intersection_y = np.zeros_like(intersection_x)
    # Vẽ điểm giao điểm
    plt.plot(intersection_x, intersection_y, 'ro', label='ngiem pt f(x) = 0')
    #hien thi do thi va chu thich
    plt.legend()
    plt.grid(True)
    plt.show()
'''


#in ket qua
def Print_data():
    print('_______________________________________________________________')
    print('Loop a              b                f(c)')
    # Tìm độ rộng lớn nhất cho mỗi cột
    column_widths = [max(len(str(row[i])) for row in data) for i in range(len(data[0]))]

    # In ra bảng với các cột căn chỉnh
    for row in data:
        for i, value in enumerate(row):
            print(str(value).ljust(column_widths[i] + 2), end='')
        print()

    print('_______________________________________________________________')



if __name__ == '__main__':
    if f(a) * f(b) > 0:
        print("nghiem cua pt f(x) = 0 ko thuoc doan [a, b]")
        print('f(a) = ', f(a))
        print('f(b) = ', f(b))
    else:
        x = bisection(a, b)
        Print_data()
        print(f'pt f(x) = 0 co 1 nghiem thuoc [{a}, {b}]: ', x)
        #graph()
