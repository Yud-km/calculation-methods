import numpy as np
print("tinh gia tri ham so f(x) = 1/x bang thuat toan lagrange.")
#bang so lieu x f(x)
x = [3.35, 3.4, 3.5, 3.6]
n = len(x)
def f(x):
    y = 1/x
    return y
f_x = np.zeros(n)
for i in range(n):
    f_x[i] = f(x[i])


x0 = 3.44# diem noi suy
def lagrange(x, f_x, x0):
    P = 0
    
    for i in range(n):
        l = 1
        for j in range(n):
            if i != j:
                l = l * (x0 - x[j])/(x[i] - x[j])

        P = P + l * f_x[i]

    print(f'f({x0}) ~ P({x0}) = ', P)



if __name__ == '__main__':
    lagrange(x,f_x,x0)