# y' = t + y = f(t, y)

import numpy as np

print("giai phuong trinh vi phan thuong y' = y + t bang phuong phap Euler cai tien.")
a = 0
b = 1
y0 = 1
#chon khoang chia deu
h = 0.1
n = round((b-a)/h)
t = np.zeros(n+1)
for i in range(1,n+1):
    t[i] = t[i-1] + h




yC = []
def f(t, y):
    return t + y

data = []
print('n  yP\t\t\tyC')
for i in range(n):
    if i == 0:
        yP = y0 + h * f(t[0], y0)
        yCi = y0 + h * (f(t[0], y0) + f(t[1], yP)) / 2
        yC.append(yCi)
    else:
        yP = yC[i-1] + h * f(t[i], yC[i-1])
        yCi = yC[i-1] + h * (f(t[i], yC[i-1]) + f(t[i+1], yP)) / 2
        yC.append(yCi)
    
    
    #print(f'{i}\t{yP}\t{yC[i]}')
    data_e = [i, yP, yC[i]]
    data.append(data_e)



# Tìm độ rộng lớn nhất cho mỗi cột
column_widths = [max(len(str(row[i])) for row in data) for i in range(len(data[0]))]

# In ra bảng với các cột căn chỉnh
for row in data:
    for i, value in enumerate(row):
        print(str(value).ljust(column_widths[i] + 2), end='')
    print()
