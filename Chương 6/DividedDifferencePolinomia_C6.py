import numpy as np

print("tinh dao ham f(x) = 1/x bang bang ti sai phan.")

#bang so lieu
x = [3.4, 3.5, 3.6]
n = len(x)


def f(x):
    return 1 / x
f_x = np.zeros(n)
for i in range(n):
    f_x[i] = f(x[i])

x0 = 3.5 # diem tinh dao ham


def table(x, f_x, x0):
    fx, fxx = 0, 0
    print(f_x)
    for k in range(1, n):
        for i in range(n - k):
            f_x[i] = (f_x[i + 1] - f_x[i])/(x[i + k] - x[i])
            print(f_x[i], end = " ")
        print()

        if k == 1:
                fx += f_x[0]
        if k == 2:
            fx += (2*x0 - x[0] - x[1]) * f_x[0]
            fxx += 2 * f_x[0]

    print(f"f'({x0}) = ", fx)
    print(f'f"({x0}) = ', fxx)



table(x,f_x,x0)