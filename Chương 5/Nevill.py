import numpy as np
#bang so lieu x f(x)
print("tinh gia tri ham so f(x) = 1/x bang thuat toan Nevill.")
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

def nevill(x, f_x, x0):
    print(f_x)
    for k in range(1,n):
        for i in range(n - k):
            f_x[i] = ((x0 - x[i])*f_x[i + 1] - (x0 - x[i+k])*f_x[i])/(x[i+k]-x[i])
        for i in range(n-k):
            print('  ',f_x[i], end = "")
        print()


nevill(x,f_x,x0)