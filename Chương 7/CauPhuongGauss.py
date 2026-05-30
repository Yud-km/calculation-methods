import numpy as np
import math

print('tinh [∫(1/x) dx] bang phuong phap cau phuong gauss.')
a = 3.1
b = 3.9
def f(x):
    return 1 / x


m = (b-a)/2
c = (b+a)/2
def F(t):
    return 1/(m*t + c)


#bang du lieu
t = [[0],
     [-1/math.sqrt(3), 1/math.sqrt(3)],
     [-math.sqrt(6), 0, math.sqrt(6)],
     [-0.8611363116, -0.3399810436, 0.3399810436, 0.8611363116]]

C = [[2],
     [1, 1],
     [5/9, 8/9, 5/9],
     [0.3478548451, 0.6521451549, 0.6521451549, 0.3478548451]]


#chon n
n = 4
I = 0
for i in range(n):
    I += C[n-1][i] * F(t[n-1][i])

I = m * I
print(f'[∫(1/x) dx] ({a}, {b}) = ', I)