import numpy as np

print("tinh dao ham f(x) = 1/x bang thuat toan lagrange.")

#bang so lieu
x = [3.4, 3.5, 3.6]
n = len(x)


def f(x):
    return 1 / x
f_x = np.zeros(n)
for i in range(n):
    f_x[i] = f(x[i])

x0 = 3.5 # diem tinh dao ham


def derivative_1(x, f_x, x0):
    res = 0
    for i in range(n):
        a = 1
        l = 2*x0
        for j in range(n):
            if i != j:
                l -= x[j]
                a *= (x[i] - x[j])

        res += f_x[i] * l / a

    return res


def derivative_2(x, f_x, x0):
    res = 0
    for i in range(n):
        a = 1
        for j in range(n):
            if i != j:
                a *= (x[i] - x[j])
        res += 2*f_x[i] / a

    return res



print(f"f'({x0}) = ", derivative_1(x, f_x, x0))
print(f'f"({x0}) = ', derivative_2(x, f_x, x0))