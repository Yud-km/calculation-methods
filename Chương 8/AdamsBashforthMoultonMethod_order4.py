# q = 1 k =3
# y' = y  + t = f(t, y)

import numpy as np
print("giai phuong trinh vi phan thuong y' = y + t bang phuong phap Adams.")

a = 0
b = 1
h = 0.001
y0 = 1
n = round((b-a)/h)
t = np.zeros(n + 1)
for i in range(1,n + 1):
    t[i] = t[i-1] + h


def f(t, y):
    return (t + y)


y = []


#tim gia tri cua f0 f1 f2 f3
#using the runge kutta order 4 method
def RungeKutta():
    for i in range(3):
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


data = []#luu du lieu xuat ra man hinh




def Adams():
    #ct hien adams bashforth
    yP = y[2] + h * (55*f(t[3], y[2]) - 59*f(t[2], y[1]) + 37*f(t[1], y[0]) - 9*f(t[0], y0)) / 24

    #ct an adams muolton
    yC = y[2] + h * (9*f(t[4], yP) + 19*f(t[3], y[2]) - 5*f(t[2], y[1]) + f(t[1], y[0])) / 24
    y.append(yC)#y[3] -> y4
    data_e = [3, yP, yC]
    data.append(data_e)


    for i in range(4, n):
        #ct hien adams bashforth
        yP = y[i-1] + h * (55*f(t[i], y[i-1]) - 59*f(t[i-1], y[i-2]) + 37*f(t[i-2], y[i-3]) - 9*f(t[i-3], y[i-4])) / 24

        #ct an adams muolton
        yC = y[i-1] + h * (9*f(t[i+1], yP) + 19*f(t[i], y[i-1]) - 5*f(t[i-1], y[i-2]) + f(t[i-2], y[i-3])) / 24
        y.append(yC)#y[i] -> y(i+1)


        data_e = [i, yP, yC]
        data.append(data_e)
        #print(f'yP = {yP}   yC = {yC}')


def Print_data():
    # Tìm độ rộng lớn nhất cho mỗi cột
    column_widths = [max(len(str(row[i])) for row in data) for i in range(len(data[0]))]

    # In ra bảng với các cột căn chỉnh
    for row in data:
        for i, value in enumerate(row):
            print(str(value).ljust(column_widths[i] + 2), end='')
        print()



if __name__ == '__main__':
    RungeKutta()
    Adams()
    
    print('n\tyP(n+1)\t\tyC(n+1)')
    for i in range(3):
        print(f'{i}  {y[i]}')
    Print_data()