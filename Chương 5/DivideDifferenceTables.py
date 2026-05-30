import numpy as np
#bang so lieu x f(x)
x = [3.2, 3.3, 3.35, 3.4, 3.5, 3.6, 3.65, 3.7]
n = len(x)
def f(x):
    y = 1/x
    return y
f_x = np.zeros(n)
for i in range(n):
    f_x[i] = f(x[i])


#diem noi suy
x0 = 3.44


def table(x, f_x):
    print(f_x)
    for k in range(1, n):
        for i in range(n - k):
            f_x[i] = (f_x[i + 1] - f_x[i])/(x[i + k] - x[i])
        print(k)
        for i in range(n - k):
            print(f_x[i], end = " ")
        print()


table(x, f_x)