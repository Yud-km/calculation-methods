import numpy as np
a = [-120, 274, -225, 85, -15, 1]#he so cua da thua
n = len(a) - 1#bac cua da thuc
print(n)
b = np.zeros(n + 1)
x = 2.5

def horner(a, x):
    b[n] = a[n]
    for i in range (n-1, -1,-1):
        b[i] = a[i] + x * b[i + 1]

    print(f'P({x}) = ', b[0])


if __name__ == '__main__':
    horner(a,x)