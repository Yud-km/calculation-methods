import numpy as np
print("tinh gia tri ham so f(x) = 1/x bang phuong phap ti sai phan.")
#bang so lieu x f(x)
x = [3.4, 3.5, 3.35, 3.6]
n = len(x)
def f(x):
    y = 1/x
    return y
f_x = np.zeros(n)
for i in range(n):
    f_x[i] = f(x[i])


#diem noi suy
x0 = 3.44


def table(x, f_x, x0):
    P = f_x[0]
    a = 1# he so truoc fi(n) : (x - x0)(x - x1)..(x - x[n-1])
    for k in range(1, n):
        a = a * (x0 - x[k -1])
        for i in range(n - k):
            f_x[i] = (f_x[i + 1] - f_x[i])/(x[i + k] - x[i])
        
        P = P + f_x[0] * a

    print(f'P({x0}) ~ f({x0}) = ',P)



table(x, f_x, x0)